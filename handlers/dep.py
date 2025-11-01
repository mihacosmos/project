from aiogram import Router, types
from aiogram.filters import Command
from services import usersbox
from services.logging_service import safe_log

router = Router()

@router.message(Command("dep"))
@router.message(lambda m: m.text and m.text.strip() in {"💰 Баланс", "Дэп 💰"})
async def dep_cmd(message: types.Message):
    user_id = message.from_user.id   # <-- добавили user_id
    try:
        balance = usersbox.get_balance(user_id=user_id)   # <-- исправили вызов
        if balance is None:
            await safe_log(message.bot, f"User {user_id} запросил баланс, но токен не задан")
            await message.answer("⚠️ Баланс недоступен. Проверь токен Usersbox.")
        else:
            await safe_log(message.bot, f"User {user_id} запросил баланс: {balance:.3f} ₽")
            await message.answer(f"💰 Баланс: {balance:.3f} ₽")
    except Exception as e:
        await safe_log(message.bot, f"Ошибка при получении баланса у {user_id}: {e}", level="ERROR")
        await message.answer(f"❌ Ошибка при получении баланса: {e}")
