from aiogram import Router, types
from aiogram.filters import Command
from services.database import (
    get_history_grouped,
    get_history_by_key,
    get_all_users,
    get_user_keys,
    get_export_dates,
    get_phones_by_date,
)
from services.utils import send_long_message, escape_html   # 👈 добавили escape_html
from config import config
from services.logging_service import safe_log

router = Router()

# ⚙️ Настройки администратора
ADMIN_ID = config.admin_id                 # твой Telegram ID
ADMIN_PASSWORD = config.admin_password        # пароль для экспорта базы
DB_ARCHIVE_PATH = config.db_path       # путь к файлу базы/архиву для экспорта

# -------------------------------
# История для обычного пользователя
# -------------------------------
@router.message(Command("history"))
@router.message(lambda m: m.text and m.text.strip() in {"История 🗄️", "История 📱"})
async def history_cmd(message: types.Message):
    # Получаем даты экспорта
    export_dates = get_export_dates(message.from_user.id)
    
    if not export_dates:
        await message.answer("📭 История экспорта пуста")
        return

    # Создаем кнопки для каждой даты
    kb = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [types.InlineKeyboardButton(
                text=f"📅 {date} ({count} номеров)",
                callback_data=f"export_date:{date}"
            )]
            for date, count in export_dates
        ]
    )
    
    await message.answer("🗄️ История экспорта по датам:", reply_markup=kb)
    
    # Логируем запрос истории
    await safe_log(message.bot, f"User {message.from_user.id} запросил историю экспорта")


@router.callback_query(lambda c: c.data.startswith("export_date:"))
async def export_date_callback(callback: types.CallbackQuery):
    _, date = callback.data.split(":", 1)
    phones = get_phones_by_date(callback.from_user.id, date)
    
    if not phones:
        await callback.message.answer("📭 Нет номеров для этой даты")
        return
    
    # Создаем кнопки для каждого номера
    kb = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [types.InlineKeyboardButton(
                text=f"📞 {phone}",
                callback_data=f"phone_detail:{phone}"
            )]
            for phone, _ in phones
        ]
    )
    
    await callback.message.answer(f"📅 Номера за {date}:", reply_markup=kb)
    await callback.answer()


@router.callback_query(lambda c: c.data.startswith("phone_detail:"))
async def phone_detail_callback(callback: types.CallbackQuery):
    _, phone = callback.data.split(":", 1)
    
    # Получаем данные по номеру
    from services.database import get_phone_data, get_data_confirmations, get_history_by_key
    
    phone_data = get_phone_data(phone)
    confirmations = get_data_confirmations(phone)
    history_data = get_history_by_key(callback.from_user.id, phone)
    
    # Формируем детальную карточку
    text = f"📞 **Карточка номера {phone}**\n\n"
    
    if phone_data:
        text += "📋 **Основные данные:**\n"
        if phone_data.get("fio"):
            text += f"👤 ФИО: {phone_data['fio']}\n"
        if phone_data.get("passport"):
            text += f"🛂 Паспорт: {phone_data['passport']}\n"
        if phone_data.get("birth_date"):
            text += f"📅 Дата рождения: {phone_data['birth_date']}\n"
        if phone_data.get("inn"):
            text += f"🏢 ИНН: {phone_data['inn']}\n"
        if phone_data.get("addresses"):
            addresses = phone_data['addresses']
            if isinstance(addresses, list) and addresses:
                text += f"📍 Адреса: {', '.join(addresses)}\n"
        text += "\n"
    
    if confirmations:
        text += "✅ **Подтверждения:**\n"
        for conf in confirmations:
            text += f"• {conf['field_name']}: {conf['field_value']} (источник: {conf['source']})\n"
        text += "\n"
    
    if history_data:
        text += "📚 **История запросов:**\n"
        for h in history_data[:5]:  # Показываем последние 5 запросов
            text += f"• {h.get('created_at', '')} - {h.get('mode', '')} - {h.get('source', '')} - {h.get('cost', 0)} ₽\n"
        text += "\n"
    
    if not phone_data and not confirmations and not history_data:
        text += "❌ Данные по номеру не найдены в базе.\n"
    
    await callback.message.answer(text, parse_mode="Markdown")
    await callback.answer()


@router.callback_query(lambda c: c.data.startswith("history_key:"))
async def history_key(callback: types.CallbackQuery):
    _, key = callback.data.split(":", 1)
    rows = get_history_by_key(callback.from_user.id, key)
    if not rows:
        await callback.message.answer("📭 Папка пуста")
        return

    safe_key = escape_html(str(key))
    text = f"📂 История по {safe_key}\n\n"
    for query, created_at, mode, source, cost, preview in rows:
        text += (
            f"🕓 {created_at}\n"
            f"🔎 Запрос: {escape_html(str(query))}\n"
            f"⚙️ Режим: {escape_html(str(mode))}\n"
            f"📂 Источник: {escape_html(str(source))}\n"
            f"💰 {cost:.3f} ₽\n"
            f"📑 {escape_html(str(preview))}\n—\n\n"
        )
    await send_long_message(callback, text)


# -------------------------------
# Админские функции
# -------------------------------
@router.message(Command("admin_browse"))
async def admin_browse(message: types.Message):
    if message.from_user.id != ADMIN_ID:
        return

    users = get_all_users()
    if not users:
        await message.answer("📭 В базе пока нет пользователей")
        return

    kb = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [types.InlineKeyboardButton(
                text=(f"👤 @{escape_html(username)} ({uid})" if username else f"👤 {escape_html(full_name) or 'Без имени'} ({uid})"),
                callback_data=f"admin_user:{uid}"
            )]
            for uid, username, full_name in users
        ]
    )
    await message.answer("👑 Админ: список пользователей", reply_markup=kb)


@router.callback_query(lambda c: c.data.startswith("admin_user:"))
async def admin_user(callback: types.CallbackQuery):
    if callback.from_user.id != ADMIN_ID:
        return

    _, uid = callback.data.split(":", 1)
    rows = get_user_keys(int(uid))
    if not rows:
        await callback.message.answer("📭 У этого пользователя нет данных")
        return

    kb = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [types.InlineKeyboardButton(
                text=f"📂 {escape_html(str(key))} ({count})",
                callback_data=f"admin_key:{uid}:{key}"
            )]
            for key, count, _ in rows
        ]
    )
    await callback.message.answer(f"👤 Пользователь {uid}: папки", reply_markup=kb)


@router.callback_query(lambda c: c.data.startswith("admin_key:"))
async def admin_key(callback: types.CallbackQuery):
    if callback.from_user.id != ADMIN_ID:
        return

    _, uid, key = callback.data.split(":", 2)
    rows = get_history_by_key(int(uid), key)
    if not rows:
        await callback.message.answer("📭 Папка пуста")
        return

    safe_key = escape_html(str(key))
    text = f"📂 История пользователя {uid} по {safe_key}\n\n"
    for query, created_at, mode, source, cost, preview in rows:
        text += (
            f"🕓 {created_at}\n"
            f"🔎 Запрос: {escape_html(str(query))}\n"
            f"⚙️ Режим: {escape_html(str(mode))}\n"
            f"📂 Источник: {escape_html(str(source))}\n"
            f"💰 {cost:.3f} ₽\n"
            f"📑 {escape_html(str(preview))}\n—\n\n"
        )
    await send_long_message(callback, text)


# -------------------------------
# Экспорт базы
# -------------------------------
@router.message(Command("admin_export"))
async def admin_export(message: types.Message):
    if message.from_user.id != ADMIN_ID:
        return
    await message.answer("🔑 Введи пароль для экспорта базы (формат: pass:пароль)")


@router.message(lambda m: m.from_user.id == ADMIN_ID and isinstance(m.text, str) and m.text.startswith("pass:"))
async def admin_password(message: types.Message):
    pwd = message.text.split(":", 1)[1].strip()
    if pwd != ADMIN_PASSWORD:
        await message.answer("❌ Неверный пароль")
        return

    try:
        await message.answer_document(types.FSInputFile(DB_ARCHIVE_PATH), caption="📦 Экспорт базы")
    except Exception as e:
        await message.answer(f"⚠️ Не удалось отправить файл: {e}")
