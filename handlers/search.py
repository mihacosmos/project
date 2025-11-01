import math, re
from decimal import Decimal
from aiogram import Router, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from services.usersbox import safe_db_search, search_all, explain_all
from services.formatter import format_document
from services.database import save_history, check_database_availability
from services.utils import send_long_message, escape_html
from services.cost_tracker import track_cost
from services.logging_service import safe_log

router = Router()
PAGE_SIZE = 3
SOURCES_PAGE_SIZE = 10
PHONE_PATTERN = re.compile(r"^\+7\d{10}$")

PRICE_PER_HIT = Decimal("0.125")  # тариф за одно совпадение

# -------------------------------
# Вспомогательные функции
# -------------------------------

def _sources_page_kb(query: str, items: list, page: int = 0) -> InlineKeyboardMarkup:
    start = page * SOURCES_PAGE_SIZE
    end = start + SOURCES_PAGE_SIZE
    slice_items = items[start:end]

    buttons = []
    for src in slice_items:
        db = src["source"]["database"]
        coll = src["source"]["collection"]
        safe_db = escape_html(db)
        safe_coll = escape_html(coll)
        
        # Проверяем, есть ли данные в локальной базе
        has_data = check_database_availability(query, db, coll)
        checkmark = "✅" if has_data else ""
        
        buttons.append([InlineKeyboardButton(
            text=f"{safe_db}/{safe_coll}{checkmark}",
            callback_data=f"confirm_db:{db}:{coll}:{query}"
        )])

    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="◀️", callback_data=f"sources_page:{query}:{page-1}"))
    if end < len(items):
        nav.append(InlineKeyboardButton(text="▶️", callback_data=f"sources_page:{query}:{page+1}"))
    if nav:
        buttons.append(nav)

    buttons.append([InlineKeyboardButton(text="Полный поиск (2.5 ₽)", callback_data=f"confirm_full:{query}")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def _kb_confirm(query: str, mode: str, db=None, coll=None) -> InlineKeyboardMarkup:
    if mode == "full":
        cb = f"do_full:{query}:0"
        text = "Полный поиск (2.5 ₽)"
    else:
        cb = f"do_db:{db}:{coll}:{query}:0"
        safe_db = escape_html(db)
        safe_coll = escape_html(coll)
        
        # Проверяем, есть ли данные в локальной базе
        has_data = check_database_availability(query, db, coll)
        checkmark = "✅" if has_data else ""
        price_text = "БЕСПЛАТНО" if has_data else "от 0.125 ₽"
        
        text = f"{safe_db}/{safe_coll}{checkmark} ({price_text})"
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"[OK] Подтвердить: {text}", callback_data=cb)]
    ])

# -------------------------------
# Хендлеры
# -------------------------------

@router.message(Command("search"))
async def search_cmd(message: types.Message):
    text = message.text or ""
    parts = text.split(maxsplit=1)
    query = parts[1] if len(parts) > 1 else ""
    if not query:
        await message.answer("❗ Укажи запрос, например: /search +79161234567")
        return

    user_id = message.from_user.id
    result = explain_all(user_id, query)

    items = result.get("data", {}).get("items", [])
    if not items:
        await message.answer("❌ Ничего не найдено")
        return

    kb = _sources_page_kb(query, items, page=0)
    await message.answer(f"🔎 Найдено совпадений: {result['data']['count']}", reply_markup=kb)
    
    # Логируем поиск
    await safe_log(message.bot, f"User {user_id} выполнил поиск: {query}")


@router.message(lambda m: m.text and PHONE_PATTERN.match(m.text.strip()))
async def auto_search(message: types.Message):
    query = message.text.strip()
    user_id = message.from_user.id
    result = explain_all(user_id, query)

    items = result.get("data", {}).get("items", [])
    if not items:
        await message.answer("❌ Ничего не найдено")
        return
    kb = _sources_page_kb(query, items, page=0)
    await message.answer(f"📞 Запрос: {query}\nНайдено совпадений: {result['data']['count']}", reply_markup=kb)
    
    # Логируем автоматический поиск
    await safe_log(message.bot, f"User {user_id} выполнил автоматический поиск: {query}")


@router.callback_query(lambda c: c.data.startswith("sources_page:"))
async def sources_page_callback(callback: types.CallbackQuery):
    _, query, page_str = callback.data.split(":", 2)
    page = int(page_str)
    user_id = callback.from_user.id
    result = explain_all(user_id, query)

    items = result.get("data", {}).get("items", [])
    kb = _sources_page_kb(query, items, page)
    try:
        await callback.message.edit_reply_markup(reply_markup=kb)
    except:
        await callback.message.answer("⚠️ Не удалось обновить список источников")


@router.callback_query(lambda c: c.data.startswith("confirm_db:"))
async def confirm_db(callback: types.CallbackQuery):
    _, db, coll, query = callback.data.split(":", 3)
    await callback.message.answer("⚠️ Поиск платный. Минимум 0.125 ₽", reply_markup=_kb_confirm(query, "db", db, coll))


@router.callback_query(lambda c: c.data.startswith("confirm_full:"))
async def confirm_full(callback: types.CallbackQuery):
    _, query = callback.data.split(":", 1)
    await callback.message.answer("⚠️ Полный поиск всегда стоит 2.5 ₽, даже если совпадений нет", reply_markup=_kb_confirm(query, "full"))


@router.callback_query(lambda c: c.data.startswith("do_db:"))
async def do_db(callback: types.CallbackQuery):
    _, db, coll, query, page_str = callback.data.split(":", 4)
    page = int(page_str)

    user_id = callback.from_user.id
    
    # Логируем начало обработки
    await safe_log(callback.bot, f"SEARCH: do_db start for {query} in {db}/{coll} by user {user_id}")
    
    # Проверяем, есть ли данные в локальной базе
    has_local_data = check_database_availability(query, db, coll)
    await safe_log(callback.bot, f"SEARCH: has_local_data={has_local_data} for {query} in {db}/{coll}")
    
    if has_local_data:
        # Если данные есть локально, получаем их из истории
        from services.database import get_history_by_key
        history_data = get_history_by_key(user_id, query)
        await safe_log(callback.bot, f"SEARCH: got {len(history_data)} history records for {query}")
        
        # Фильтруем по источнику (history_data содержит кортежи: query, created_at, mode, source, cost, preview)
        relevant_history = [h for h in history_data if h[3] == f"{db}/{coll}"]  # h[3] = source
        await safe_log(callback.bot, f"SEARCH: found {len(relevant_history)} relevant records for {db}/{coll}")
        
        if relevant_history:
            # Используем данные из истории
            text = f"📂 {escape_html(db)}/{escape_html(coll)} ✅ (БЕСПЛАТНО - данные из локальной базы)\n\n"
            for h in relevant_history:
                text += f"📅 {h[1]}\n"  # h[1] = created_at
                text += f"💰 Стоимость: {h[4]} ₽\n"  # h[4] = cost
                text += f"📝 {h[5]}\n\n"  # h[5] = preview
            
            await callback.message.answer(text)
            await callback.answer()
            await safe_log(callback.bot, f"SEARCH: sent local data for {query} in {db}/{coll}")
            return
        else:
            await safe_log(callback.bot, f"SEARCH: no relevant history found for {query} in {db}/{coll}, falling back to paid search")
    
    # Если данных нет локально, делаем платный запрос
    r = safe_db_search(user_id, db, coll, query, count=25)

    docs = r.get("data", {}).get("data", {}).get("items", [])
    if not docs:
        await callback.message.answer("❌ Ничего не найдено")
        return

    total_pages = math.ceil(len(docs) / PAGE_SIZE)
    start, end = page * PAGE_SIZE, (page + 1) * PAGE_SIZE
    docs_page = docs[start:end]

    safe_db = escape_html(db)
    safe_coll = escape_html(coll)

    text = f"📂 {safe_db}/{safe_coll} | Страница {page+1}/{total_pages}\n\n" \
           + "\n\n".join(format_document(d) for d in docs_page)

    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="◀️", callback_data=f"do_db:{db}:{coll}:{query}:{page-1}"))
    if page < total_pages - 1:
        nav.append(InlineKeyboardButton(text="▶️", callback_data=f"do_db:{db}:{coll}:{query}:{page+1}"))
    kb = InlineKeyboardMarkup(inline_keyboard=[nav] if nav else [])

    planned_cost = Decimal(len(docs)) * PRICE_PER_HIT
    fact_cost = Decimal(str(r.get("fact_cost", 0)))

    await track_cost(
        bot=callback.bot,
        user_id=callback.from_user.id,
        phone=query,
        planned_cost=float(planned_cost),
        fact_cost=float(fact_cost)
    )

    user = callback.from_user
    save_history(
        user_id=user.id,
        query=query,
        mode="db",
        source=f"{db}/{coll}",
        cost=float(fact_cost or planned_cost),
        preview=text[:200],
        username=user.username,
        full_name=" ".join(filter(None, [user.first_name, user.last_name]))
    )

    await send_long_message(callback, text, reply_markup=kb)


@router.callback_query(lambda c: c.data.startswith("do_full:"))
async def do_full(callback: types.CallbackQuery):
    _, query, page_str = callback.data.split(":", 2)
    page = int(page_str)

    user_id = callback.from_user.id
    r = search_all(user_id, query)

    items = r.get("data", {}).get("items", [])
    docs_all = []
    for src in items:
        db, coll = src["source"]["database"], src["source"]["collection"]
        for d in src.get("hits", {}).get("items", []):
            docs_all.append((db, coll, d))

    if not docs_all:
        await callback.message.answer("❌ Документов нет")
        return

    total_pages = math.ceil(len(docs_all) / PAGE_SIZE)
    start, end = page * PAGE_SIZE, (page + 1) * PAGE_SIZE
    docs_page = docs_all[start:end]

    reply_parts = []
    for db, coll, d in docs_page:
        safe_db = escape_html(db)
        safe_coll = escape_html(coll)
        reply_parts.append(f"📂 {safe_db}/{safe_coll}:\n{format_document(d)}")

    text = f"🌐 Полный поиск | Страница {page+1}/{total_pages}\n\n" + "\n\n".join(reply_parts)

    # кнопки навигации
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="◀️", callback_data=f"do_full:{query}:{page-1}"))
    if page < total_pages - 1:
        nav.append(InlineKeyboardButton(text="▶️", callback_data=f"do_full:{query}:{page+1}"))
    kb = InlineKeyboardMarkup(inline_keyboard=[nav] if nav else [])

    user = callback.from_user

    # фиксированная стоимость полного поиска
    planned_cost = Decimal("2.5")
    fact_cost = planned_cost  # для полного поиска всегда фикс

    # трекаем расходы
    await track_cost(
        bot=callback.bot,
        user_id=user.id,
        phone=query,
        planned_cost=float(planned_cost),
        fact_cost=float(fact_cost)
    )

    # сохраняем в историю
    save_history(
        user_id=user.id,
        query=query,
        mode="full",
        source="ALL",
        cost=float(fact_cost),
        preview=text[:200],
        username=user.username,
        full_name=" ".join(filter(None, [user.first_name, user.last_name]))
    )

    # отправляем результат
    await send_long_message(callback, text, reply_markup=kb)
