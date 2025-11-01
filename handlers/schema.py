from aiogram import Router, types
from aiogram.filters import Command
from services.formatter import get_schema
from services.utils import escape_html
from services.logging_service import safe_log

router = Router()

@router.message(Command("schema"))
async def schema_cmd(message: types.Message):
    text = message.text or ""
    parts = text.split(maxsplit=2)
    if len(parts) != 3:
        await message.answer("❗ Использование: /schema <db> <collection>")
        return

    db, collection = parts[1], parts[2]
    
    # Валидация входных данных
    if not db or not collection:
        await message.answer("❗ Имя базы данных и коллекции не могут быть пустыми")
        return
    
    if len(db) > 100 or len(collection) > 100:
        await message.answer("❗ Имя базы данных или коллекции слишком длинное")
        return
    
    # Проверяем на недопустимые символы
    if not db.replace("_", "").replace("-", "").isalnum():
        await message.answer("❗ Имя базы данных содержит недопустимые символы")
        return
    
    if not collection.replace("_", "").replace("-", "").isalnum():
        await message.answer("❗ Имя коллекции содержит недопустимые символы")
        return

    try:
        fields = get_schema(db, collection)
        if not fields:
            await message.answer("⚠️ Схема не найдена")
            return

        reply = "\n".join([f"🔹 {escape_html(f)}" for f in fields])
        safe_db = escape_html(db)
        safe_collection = escape_html(collection)
        await message.answer(f"📋 Схема `{safe_db}/{safe_collection}`:\n{reply}", parse_mode="HTML")
        
        # Логируем успешный запрос
        await safe_log(message.bot, f"User {message.from_user.id} запросил схему {db}/{collection}")
    except Exception as e:
        await safe_log(message.bot, f"Ошибка при получении схемы {db}/{collection} для user {message.from_user.id}: {e}", level="ERROR")
        await message.answer(f"❌ Ошибка при получении схемы: {e}")
