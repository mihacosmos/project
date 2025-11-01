import time, re, io, csv, asyncio
from typing import List, Dict
from aiogram import Router, types, F
from aiogram.types import BufferedInputFile, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State

from services.exporter import (
    aggregate_personal_data,
    export_to_excel,
    export_to_csv_amo,
    format_record_text,
)
from config import config
from services.usersbox import explain, safe_db_search, set_token
from services.database import (
    get_user_api,
    save_export_input,
    save_export_results,
    get_phone_data,
    save_phone_data,
    add_data_confirmation,
    is_data_complete,
    find_phone_in_history,
)
from services.session_service import is_passport_mode_enabled, session_service
from services.utils import (
    escape_html,
    edit_or_send_message,
    kb_export_entry,
)
from services.logging_service import safe_log

# Для XLSX
try:
    import openpyxl
except ImportError:
    openpyxl = None

router = Router()

# ---------- FSM состояния ----------
class ExportStates(StatesGroup):
    waiting_for_file = State()
    waiting_for_text = State()
    waiting_for_comment = State()

# ---------- глобальные переменные ----------
TABLE_CHANNEL_ID = config.table_channel_id   # канал для таблиц

# ---------- нормализация номеров ----------
def normalize_phone_safe(raw: str) -> str | None:
    s = "".join(ch for ch in str(raw) if ch.isdigit() or ch == "+")
    if s.startswith("+7") and len(s) == 12 and s[1:].isdigit():
        return s
    if s.startswith("7") and len(s) == 11 and s.isdigit():
        return "+7" + s[1:]
    if s.startswith("8") and len(s) == 11 and s.isdigit():
        return "+7" + s[1:]
    return None

async def extract_phones_from_document(document: types.Document, bot) -> list[str]:
    # Проверяем размер файла
    if document.file_size and document.file_size > config.max_file_size:
        raise ValueError(f"Файл слишком большой. Максимальный размер: {config.max_file_size // (1024*1024)}MB")
    
    buf = io.BytesIO()
    await bot.download(document, destination=buf)
    buf.seek(0)
    filename = (document.file_name or "").lower()

    phones = []
    if filename.endswith(".txt"):
        content = buf.read().decode("utf-8", errors="ignore")
        candidates = [ln.strip() for ln in content.splitlines()]
        phones = [p for p in (normalize_phone_safe(x) for x in candidates) if p]

    elif filename.endswith(".csv"):
        text = buf.read().decode("utf-8", errors="ignore")
        reader = csv.reader(io.StringIO(text))
        for row in reader:
            for cell in row:
                p = normalize_phone_safe(cell)
                if p:
                    phones.append(p)

    elif filename.endswith(".xlsx"):
        if openpyxl is None:
            raise RuntimeError("Для чтения XLSX установи пакет: pip install openpyxl")
        wb = openpyxl.load_workbook(buf, read_only=True, data_only=True)
        ws = wb.active
        for row in ws.iter_rows(values_only=True):
            for cell in row:
                if cell is None:
                    continue
                p = normalize_phone_safe(cell)
                if p:
                    phones.append(p)
    else:
        content = buf.read().decode("utf-8", errors="ignore")
        candidates = [ln.strip() for ln in content.splitlines()]
        phones = [p for p in (normalize_phone_safe(x) for x in candidates) if p]

    # убираем дубликаты
    seen, unique = set(), []
    for p in phones:
        if p not in seen:
            seen.add(p)
            unique.append(p)
    return unique

# ---------- клавиатуры ----------
def kb_stop() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⏹️ Стоп", callback_data="export_stop")]
    ])

def kb_export_choice() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="XLSX [EXEL]", callback_data="export_format:xlsx"),
            InlineKeyboardButton(text="CSV [AMO]",  callback_data="export_format:csv"),
        ],
        [InlineKeyboardButton(text="AMO teleport", callback_data="export_amo_teleport")]
    ])

def kb_start_export() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Начать выгрузку", callback_data="start_export_csv")]
    ])

# ---------- вход по reply‑кнопке ----------
@router.message(F.text == "📦 ЭКСПОРТ ДАННЫХ")
async def export_entry_msg(message: types.Message):
    await message.answer("Выбери способ загрузки номеров:", reply_markup=kb_export_entry())
    
    # Логируем вход в экспорт
    await safe_log(message.bot, f"User {message.from_user.id} вошел в экспорт данных")

# ---------- загрузка файла ----------
@router.callback_query(F.data == "export_upload_file")
async def export_upload_file(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.answer("📎 Пришли файл (TXT, CSV, XLSX) с номерами. Номера начинаются с 7, плюс не обязателен.")
    await state.set_state(ExportStates.waiting_for_file)
    
    # Логируем выбор загрузки файла
    await safe_log(callback.bot, f"User {callback.from_user.id} выбрал загрузку файла для экспорта")
    
    await callback.answer()

@router.message(F.document, ExportStates.waiting_for_file)
async def handle_export_doc(message: types.Message, state: FSMContext):
    try:
        phones = await extract_phones_from_document(message.document, message.bot)
        if not phones:
            await message.answer("❗ В файле не найдено ни одного валидного номера.")
            return
        # DEBUG: сколько номеров распарсили
        await safe_log(message.bot, f"EXPORT: parsed {len(phones)} phones from file '{message.document.file_name}' → {phones[:5]}...")

        session_service.set_export_phones(message.from_user.id, phones)
        try:
            save_export_input(message.from_user.id, phones, source="file", filename=message.document.file_name)
            await safe_log(message.bot, f"EXPORT: saved input to DB for user {message.from_user.id} (source=file)")
        except Exception as db_err:
            await safe_log(message.bot, f"EXPORT: failed to save input for user {message.from_user.id}: {db_err}", level="ERROR")
        
        await message.answer(f"📎 Найдено номеров: {len(phones)}. Выбери формат:", reply_markup=kb_export_choice())
        
        # Логируем загрузку файла
        await safe_log(message.bot, f"User {message.from_user.id} загрузил файл с {len(phones)} номерами")
    except RuntimeError as e:
        await message.answer(f"⚠️ {e}")
        await safe_log(message.bot, f"Ошибка при обработке файла для user {message.from_user.id}: {e}", level="ERROR")
    except Exception as e:
        await message.answer(f"⚠️ Ошибка при обработке файла: {e}")
        await safe_log(message.bot, f"Ошибка при обработке файла для user {message.from_user.id}: {e}", level="ERROR")
    finally:
        await state.clear()

# ---------- ввод текста ----------
@router.callback_query(F.data == "export_enter_phones")
async def export_enter_phones(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.answer("📝 Вводи номера по одному (7XXXXXXXXXX, +7XXXXXXXXXX или 8XXXXXXXXXX) через запятую, пробел или с новой строки.")
    await state.set_state(ExportStates.waiting_for_text)
    
    # Логируем выбор ввода номеров
    await safe_log(callback.bot, f"User {callback.from_user.id} выбрал ввод номеров для экспорта")
    
    await callback.answer()

@router.message(F.text, ExportStates.waiting_for_text)
async def handle_export_text(message: types.Message, state: FSMContext):
    parts = re.split(r"[,\n\r\s]+", message.text)
    phones = [p for p in (normalize_phone_safe(x) for x in parts if x.strip()) if p]
    if not phones:
        await message.answer("❗ Не найдено ни одного валидного номера.")
        await state.clear()
        return
    # DEBUG: сколько номеров распарсили из текста
    await safe_log(message.bot, f"EXPORT: parsed {len(phones)} phones from text → {phones[:5]}...")

    session_service.set_export_phones(message.from_user.id, phones)
    try:
        save_export_input(message.from_user.id, phones, source="manual")
        await safe_log(message.bot, f"EXPORT: saved input to DB for user {message.from_user.id} (source=manual)")
    except Exception as db_err:
        await safe_log(message.bot, f"EXPORT: failed to save input for user {message.from_user.id}: {db_err}", level="ERROR")
    
    await message.answer(f"📝 Номеров: {len(phones)}. Выбери формат:", reply_markup=kb_export_choice())
    
    # Логируем ввод номеров
    await safe_log(message.bot, f"User {message.from_user.id} ввел {len(phones)} номеров вручную")
    await state.clear()

# ---------- выбор формата ----------
@router.callback_query(F.data.startswith("export_format:"))
async def export_format(callback: types.CallbackQuery, state: FSMContext):
    _, fmt = callback.data.split(":", 1)
    session = session_service.get_export_session(callback.from_user.id)
    if not session or not session.phones:
        await callback.message.answer("⚠️ Сессия экспорта не найдена. Нажми «📦 ЭКСПОРТ ДАННЫХ» снова.")
        await safe_log(callback.bot, f"User {callback.from_user.id} попытался экспортировать без сессии", level="ERROR")
        return

    token = get_user_api(callback.from_user.id)
    if not token:
        await callback.message.edit_text(
            "❌ API токен не установлен!\n\n"
            "Для работы с экспортом необходимо установить API ключ:\n"
            "• Нажмите кнопку API в главном меню\n"
            "• Или используйте команду /api ваш токен\n\n"
            "После установки токена повторите попытку экспорта."
        )
        await safe_log(callback.bot, f"EXPORT: usersbox token NOT FOUND for user {callback.from_user.id}", level="ERROR")
        return
    
    set_token(token)
    await safe_log(callback.bot, f"EXPORT: usersbox token set for user {callback.from_user.id} (masked)")

    phones: List[str] = session.phones
    bot = callback.bot
    progress_msg = await callback.message.answer("🔎 Готовлю данные...", reply_markup=kb_stop())
    last_update = time.time()
    
    # Логируем начало обработки
    await safe_log(bot, f"User {callback.from_user.id} начал обработку {len(phones)} номеров в формате {fmt}")

    records = []
    for idx, phone in enumerate(phones, 1):
        if session.stop:
            break
        
        # Проверяем существующие данные в базе
        existing_data = get_phone_data(phone)
        passport_mode = is_passport_mode_enabled()
        data_completeness = is_data_complete(phone, passport_mode)
        
        # Если данных нет в phone_data, ищем в истории
        if not existing_data:
            history_data = find_phone_in_history(phone, callback.from_user.id)
            if history_data:
                await safe_log(bot, f"EXPORT: found {phone} in history, but no complete data")
                # Можно добавить логику для использования данных из истории
            else:
                await safe_log(bot, f"EXPORT: {phone} not found in database or history")
        
        await safe_log(bot, f"EXPORT: checking existing data for {phone} - complete={data_completeness['complete']}")
        
        # Если данные уже полные - используем их
        if existing_data and data_completeness["complete"]:
            await safe_log(bot, f"EXPORT: using existing complete data for {phone}")
            records.append(existing_data)
            continue
        
        # Если данных нет или они неполные - ищем недостающие
        docs = []
        try:
            await safe_log(bot, f"EXPORT: explain() start for {phone}")
            # Убираем сообщения в канал для избежания flood control
            # await bot.send_message(
            #     TABLE_CHANNEL_ID,
            #     f"🔍 Начинаю поиск для {phone}...",
            #     parse_mode="HTML"
            # )
            
            try:
                # Добавляем задержку между запросами для избежания rate limit
                await asyncio.sleep(0.5)  # 500ms задержка
                exp = explain(callback.from_user.id, phone, user_token=token)
                items = exp.get("data", {}).get("items", [])
                await safe_log(bot, f"EXPORT: explain() got {len(items)} items for {phone}")
                # Убираем сообщения в канал для избежания flood control
                # await bot.send_message(
                #     TABLE_CHANNEL_ID,
                #     f"✅ Поиск завершен для {phone}: {len(items)} совпадений",
                #     parse_mode="HTML"
                # )
            except Exception as explain_error:
                await safe_log(bot, f"EXPORT: explain() failed for {phone}: {explain_error}", level="ERROR")
                # Убираем сообщения в канал для избежания flood control
                # await bot.send_message(
                #     TABLE_CHANNEL_ID,
                #     f"❌ Ошибка поиска для {phone}: {explain_error}",
                #     parse_mode="HTML"
                # )
                # Продолжаем с пустым списком
                items = []
            # Сортируем базы по приоритету (приоритетные сначала)
            priority_bases = set(config.priority_bases)
            sorted_items = sorted(items, key=lambda x: (
                0 if f"{x['source']['database']}/{x['source']['collection']}" in priority_bases else 1,
                config.source_priority.get(f"{x['source']['database']}/{x['source']['collection']}", 999)
            ))
            
            found_passport = False
            fio_confirmations = 0
            current_fio = None
            
            for it in sorted_items:
                db, coll = it["source"]["database"], it["source"]["collection"]
                source_key = f"{db}/{coll}"
                
                # Логика остановки зависит от режима паспорта
                if passport_mode:
                    # Расширенный режим: паспорт - абсолютный приоритет, ФИО - достаточно 2 подтверждений
                    if found_passport or fio_confirmations >= 2:
                        await safe_log(bot, f"EXPORT: stopping search for {phone} - passport={found_passport}, fio_confirmations={fio_confirmations}")
                        break
                else:
                    # Упрощенный режим: только ФИО, паспорт вторичен
                    if fio_confirmations >= 2:
                        await safe_log(bot, f"EXPORT: stopping search for {phone} - fio_confirmations={fio_confirmations} (passport mode disabled)")
                        break
                
                await safe_log(bot, f"EXPORT: safe_db_search start db={db} coll={coll} phone={phone}")
                # Добавляем задержку между запросами к API для избежания rate limit
                await asyncio.sleep(0.3)  # 300ms задержка между запросами к разным базам
                r = safe_db_search(callback.from_user.id, db, coll, phone, count=25, user_token=token)
                found = len(r.get("data", {}).get("data", {}).get("items", []))
                await safe_log(bot, f"EXPORT: safe_db_search done db={db} coll={coll} phone={phone} → {found} docs")
                
                # Обрабатываем найденные документы
                for item in r.get("data", {}).get("data", {}).get("items", []):
                    doc_source = {
                        "data": item,
                        "source": source_key,
                        "formatted": format_record_text(item, phone)
                    }
                    docs.append(doc_source)
                    
                    # Проверяем на паспорт (только в расширенном режиме)
                    if passport_mode and not found_passport:
                        passport = item.get("passport") or item.get("document_number") or item.get("document")
                        if passport:
                            found_passport = True
                            await safe_log(bot, f"EXPORT: found passport for {phone} in {source_key}: {passport}")
                            break  # Выходим из цикла по документам
                    
                    # Проверяем ФИО для подтверждения
                    if fio_confirmations < 2:
                        fio = None
                        if "full_name" in item:
                            if isinstance(item["full_name"], list) and item["full_name"]:
                                fio = str(item["full_name"][0]).strip()
                            elif isinstance(item["full_name"], str):
                                fio = item["full_name"].strip()
                        elif any(k in item for k in ("surname", "name", "middle_name")):
                            fio = " ".join(filter(None, [
                                item.get("surname"), item.get("name"), item.get("middle_name")
                            ])).strip()
                        elif any(k in item for k in ("last_name", "first_name", "middle_name")):
                            fio = " ".join(filter(None, [
                                item.get("last_name"), item.get("first_name"), item.get("middle_name")
                            ])).strip()
                        
                        if fio:
                            if current_fio is None:
                                current_fio = fio
                                fio_confirmations = 1
                            elif current_fio == fio:
                                fio_confirmations += 1
                                await safe_log(bot, f"EXPORT: fio confirmed for {phone} in {source_key}: {fio} (confirmations={fio_confirmations})")
                            else:
                                # Разные ФИО - сбрасываем счетчик
                                current_fio = fio
                                fio_confirmations = 1
                
                # Если нашли паспорт (в расширенном режиме) - выходим из цикла по базам
                if passport_mode and found_passport:
                    break
            await safe_log(bot, f"EXPORT: aggregate start for {phone}, docs={len(docs)}")
            aggregated_data = aggregate_personal_data(docs, phone, passport_mode)
            
            # Сохраняем данные в базу с подтверждениями
            if docs:
                save_phone_data(phone, aggregated_data)
                
                # Добавляем подтверждения для найденных полей
                for doc in docs:
                    source_key = doc["source"]
                    doc_data = doc["data"]
                    
                    # Подтверждение ФИО
                    fio = None
                    if "full_name" in doc_data:
                        if isinstance(doc_data["full_name"], list) and doc_data["full_name"]:
                            fio = str(doc_data["full_name"][0]).strip()
                        elif isinstance(doc_data["full_name"], str):
                            fio = doc_data["full_name"].strip()
                    elif any(k in doc_data for k in ("surname", "name", "middle_name")):
                        fio = " ".join(filter(None, [
                            doc_data.get("surname"), doc_data.get("name"), doc_data.get("middle_name")
                        ])).strip()
                    elif any(k in doc_data for k in ("last_name", "first_name", "middle_name")):
                        fio = " ".join(filter(None, [
                            doc_data.get("last_name"), doc_data.get("first_name"), doc_data.get("middle_name")
                        ])).strip()
                    
                    if fio:
                        add_data_confirmation(phone, "fio", fio, source_key)
                    
                    # Подтверждение паспорта
                    passport = doc_data.get("passport") or doc_data.get("document_number") or doc_data.get("document")
                    if passport:
                        add_data_confirmation(phone, "passport", str(passport), source_key)
            
            records.append(aggregated_data)
            await safe_log(bot, f"EXPORT: aggregate done for {phone}")
        except Exception as e:
            await safe_log(bot, f"ERROR explain({phone}): {e}", level="ERROR")
            # Продолжаем обработку даже при ошибке
            records.append(aggregate_personal_data([], phone))

        if time.time() - last_update >= 1:
            await edit_or_send_message(
                callback.message,
                f"📞 Обработка {idx}/{len(phones)}: {escape_html(phone)}",
                last_msg=progress_msg
            )
            last_update = time.time()

    # сохраняем результаты в сессию и базу
    try:
        session_service.set_export_records(callback.from_user.id, records)
        await safe_log(bot, f"EXPORT: saving results to DB for user {callback.from_user.id}, records={len(records)}")
        save_export_results(callback.from_user.id, phones, records, fmt)
        await safe_log(bot, f"EXPORT: results saved for user {callback.from_user.id}")
        
        # Логируем завершение обработки
        await safe_log(callback.bot, f"User {callback.from_user.id} завершил обработку {len(phones)} номеров в формате {fmt}")
    except Exception as e:
        await safe_log(callback.bot, f"Ошибка при сохранении результатов для user {callback.from_user.id}: {e}", level="ERROR")

    # Обновим прогресс-сообщение: данные готовы
    try:
        await edit_or_send_message(
            callback.message,
            f"[OK] Данные готовы. Записей: {len(records)}",
            last_msg=progress_msg
        )
    except Exception:
        pass

    # если формат XLSX — сразу выгружаем
    if fmt == "xlsx":
        try:
            wb = export_to_excel(records)
            buf = io.BytesIO()
            wb.save(buf)
            buf.seek(0)
            await callback.message.answer_document(
                BufferedInputFile(buf.getvalue(), filename="export.xlsx"),
                caption="Готово [OK] (XLSX)"
            )
            
            # Логируем успешный экспорт
            await safe_log(callback.bot, f"User {callback.from_user.id} успешно экспортировал {len(records)} записей в XLSX")
            # Уберём сообщение прогресса
            try:
                await progress_msg.delete()
            except Exception:
                pass
        except Exception as e:
            await safe_log(callback.bot, f"Ошибка при экспорте XLSX для user {callback.from_user.id}: {e}", level="ERROR")
            await callback.message.answer(f"❌ Ошибка при экспорте XLSX: {e}")
        
        await state.clear()
    else:
        # для CSV сначала спрашиваем комментарий
        try:
            await callback.message.answer(
                "Комментировать базу?\nНапиши слово в чат. "
                "Без комментария выгрузка невозможна."
            )
            await state.set_state(ExportStates.waiting_for_comment)
        except Exception as e:
            await safe_log(callback.bot, f"Ошибка при переходе к комментарию для user {callback.from_user.id}: {e}", level="ERROR")
            await callback.message.answer(f"❌ Ошибка при переходе к комментарию: {e}")


# ---------- комментарий к CSV ----------
@router.message(F.text, ExportStates.waiting_for_comment)
async def handle_export_comment(message: types.Message, state: FSMContext):
    session = session_service.get_export_session(message.from_user.id)
    if not session or not session.records:
        await message.answer("⚠️ Нет данных для экспорта. Попробуй заново.")
        await safe_log(message.bot, f"User {message.from_user.id} попытался установить комментарий без данных", level="ERROR")
        return

    comment = (message.text or "").strip()
    if not comment:
        await message.answer("❗ Нужно ввести непустой комментарий.")
        await safe_log(message.bot, f"User {message.from_user.id} попытался установить пустой комментарий", level="ERROR")
        return

    try:
        # сохраняем комментарий в сессию
        session_service.set_export_comment(message.from_user.id, comment)

        # Логируем установку комментария
        await safe_log(message.bot, f"User {message.from_user.id} установил комментарий для экспорта: {comment}")

        # подтверждаем пользователю и показываем кнопку
        await message.answer(
            "[OK] Ваш коммент успешно указался",
            reply_markup=kb_start_export()
        )
    except Exception as e:
        await safe_log(message.bot, f"Ошибка при установке комментария для user {message.from_user.id}: {e}", level="ERROR")
        await message.answer(f"❌ Ошибка при установке комментария: {e}")


# ---------- кнопка «Начать выгрузку» ----------
@router.callback_query(F.data == "start_export_csv")
async def start_export_csv(callback: types.CallbackQuery, state: FSMContext):
    session = session_service.get_export_session(callback.from_user.id)
    if not session or not session.records:
        await callback.message.answer("⚠️ Нет данных для экспорта. Попробуй заново.")
        await safe_log(callback.bot, f"User {callback.from_user.id} попытался экспортировать CSV без данных", level="ERROR")
        return

    # Проверяем API токен
    token = get_user_api(callback.from_user.id)
    if not token:
        await callback.message.answer(
            "❌ **API токен не установлен!**\n\n"
            "Для работы с экспортом необходимо установить API ключ:\n"
            "• Нажмите кнопку **API** в главном меню\n"
            "• Или используйте команду `/api ваш токен`\n\n"
            "После установки токена повторите попытку экспорта.",
            parse_mode="Markdown"
        )
        await safe_log(callback.bot, f"EXPORT CSV: usersbox token NOT FOUND for user {callback.from_user.id}", level="ERROR")
        return

    records = session.records
    comment = session.comment
    if not comment:
        await callback.message.answer("❗ Нужно ввести комментарий перед выгрузкой CSV.")
        await safe_log(callback.bot, f"User {callback.from_user.id} попытался экспортировать CSV без комментария", level="ERROR")
        return

    try:
        buf = export_to_csv_amo(records, comment=comment)
        await callback.message.answer_document(
            BufferedInputFile(buf.getvalue(), filename="export.csv"),
            caption=f"Готово [OK] (комментарий: {comment})"
        )

        # Логируем успешный экспорт
        await safe_log(callback.bot, f"User {callback.from_user.id} успешно экспортировал {len(records)} записей в CSV")
    except Exception as e:
        await safe_log(callback.bot, f"Ошибка при экспорте CSV для user {callback.from_user.id}: {e}", level="ERROR")
        await callback.message.answer(f"❌ Ошибка при экспорте CSV: {e}")
    finally:
        try:
            await state.clear()
            await callback.answer()
        except Exception as e:
            await safe_log(callback.bot, f"Ошибка при очистке состояния для user {callback.from_user.id}: {e}", level="ERROR")


# ---------- кнопка «AMO teleport» ----------
@router.callback_query(F.data == "export_amo_teleport")
async def export_amo_teleport(callback: types.CallbackQuery, state: FSMContext):
    session = session_service.get_export_session(callback.from_user.id)
    if not session or not session.records:
        await callback.message.answer("⚠️ Нет данных для экспорта. Попробуй заново.")
        await safe_log(callback.bot, f"User {callback.from_user.id} попытался экспортировать AMO teleport без данных", level="ERROR")
        return

    # Проверяем API токен
    token = get_user_api(callback.from_user.id)
    if not token:
        await callback.message.answer(
            "❌ **API токен не установлен!**\n\n"
            "Для работы с экспортом необходимо установить API ключ:\n"
            "• Нажмите кнопку **API** в главном меню\n"
            "• Или используйте команду `/api ваш токен`\n\n"
            "После установки токена повторите попытку экспорта.",
            parse_mode="Markdown"
        )
        await safe_log(callback.bot, f"EXPORT AMO: usersbox token NOT FOUND for user {callback.from_user.id}", level="ERROR")
        return

    records = session.records
    comment = session.comment or "AMO teleport export"

    try:
        buf = export_to_csv_amo(records, comment=comment)
        await callback.message.answer_document(
            BufferedInputFile(buf.getvalue(), filename="amo_teleport.csv"),
            caption=f"AMO teleport готов [OK] (комментарий: {comment})"
        )

        # Логируем успешный экспорт
        await safe_log(callback.bot, f"User {callback.from_user.id} успешно экспортировал {len(records)} записей в AMO teleport")
    except Exception as e:
        await safe_log(callback.bot, f"Ошибка при экспорте AMO teleport для user {callback.from_user.id}: {e}", level="ERROR")
        await callback.message.answer(f"❌ Ошибка при экспорте AMO teleport: {e}")
    finally:
        try:
            await state.clear()
            await callback.answer()
        except Exception as e:
            await safe_log(callback.bot, f"Ошибка при очистке состояния для user {callback.from_user.id}: {e}", level="ERROR")


# ---------- кнопка «Стоп» ----------
@router.callback_query(F.data == "export_stop")
async def export_stop(callback: types.CallbackQuery, state: FSMContext):
    session = session_service.get_export_session(callback.from_user.id)
    if session:
        session_service.set_export_stop(callback.from_user.id, True)
        await safe_log(callback.bot, f"User {callback.from_user.id} остановил экспорт")
        await callback.message.answer("⏹️ Экспорт остановлен")
    else:
        await callback.message.answer("⚠️ Нет активного экспорта для остановки")
    
    await callback.answer()
