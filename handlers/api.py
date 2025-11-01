from aiogram import Router, types, F
from aiogram.filters import Command
import logging

from services.database import set_user_api, get_user_api
from services import usersbox
from services.logging_service import safe_log

api_router = Router()

def mask_token(token: str) -> str:
    """Маскирует ключ: первые 5 и последние 5 символов"""
    if not token or len(token) <= 10:
        return token
    return f"{token[:5]}...{token[-5:]}"


# -------------------------------
# /api — сохранить персональный ключ
# -------------------------------
@api_router.message(Command("api"))
async def cmd_api(message: types.Message):
    """Обработчик команды /api - запрашивает API ключ."""
    text = (
        "🔑 **Управление API ключом**\n\n"
        "Введите ваш API ключ для Usersbox:\n"
        "• Ключ будет сохранен и привязан к вашему аккаунту\n"
        "• Используется для всех запросов к базе данных\n\n"
        "Пример: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`"
    )
    await message.answer(text, parse_mode="Markdown")
    await safe_log(message.bot, f"User {message.from_user.id} запросил смену API ключа через команду /api")


# -------------------------------
# Обработчик ввода API ключа
# -------------------------------
@api_router.message(F.text.regexp(r"^eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+$"))
async def handle_api_token_input(message: types.Message):
    """Обработчик ввода API токена."""
    token = message.text.strip()
    user_id = message.from_user.id
    
    # Логируем получение токена
    await safe_log(message.bot, f"API TOKEN INPUT: user {user_id} sent token (length: {len(token)})")

    # Валидация токена
    if not token or len(token) < 10:
        await message.reply("❌ Токен слишком короткий или пустой")
        return

    if len(token) > 1000:
        await message.reply("❌ Токен слишком длинный")
        return

    try:
        set_user_api(user_id, token)
        logging.info(f"[API] user={user_id} token={mask_token(token)}")
        await safe_log(message.bot, f"API TOKEN SAVED: user {user_id} token saved successfully")
        
        # Проверяем, что токен действительно сохранился
        from services.database import get_user_api
        saved_token = get_user_api(user_id)
        await safe_log(message.bot, f"API TOKEN VERIFY: user {user_id} token exists: {bool(saved_token)}")
        
        text = (
            "✅ **API ключ успешно сохранен!**\n\n"
            "🔑 Ваш ключ привязан к аккаунту\n"
            "📊 Теперь используется для всех запросов\n"
            "🔄 Можете продолжать работу с ботом"
        )
        await message.answer(text, parse_mode="Markdown")
        
    except Exception as e:
        logging.error(f"[API] Ошибка при сохранении токена для user={user_id}: {e}")
        await safe_log(message.bot, f"Ошибка при сохранении токена для user {user_id}: {e}", level="ERROR")
        
        text = (
            "❌ **Ошибка при сохранении API ключа**\n\n"
            "Попробуйте еще раз или обратитесь к администратору."
        )
        await message.answer(text, parse_mode="Markdown")


# -------------------------------
# /balance — показать баланс
# -------------------------------
@api_router.message(Command("balance"))
async def cmd_balance(message: types.Message):
    user_id = message.from_user.id
    try:
        data = usersbox.get_me(user_id=user_id)   # напрямую вызываем get_me
        if data.get("status") == "success":
            balance = data.get("data", {}).get("balance")
            await safe_log(message.bot, f"User {user_id} запросил баланс: {balance} ₽")
            await message.reply(f"💰 Ваш баланс: {balance} ₽")
        else:
            await safe_log(message.bot, f"User {user_id} не смог получить баланс")
            await message.reply("⚠️ Не удалось получить баланс. Проверьте ключ.")
    except Exception as e:
        await safe_log(message.bot, f"Ошибка при получении баланса для user {user_id}: {e}", level="ERROR")
        await message.reply(f"❌ Ошибка при получении баланса: {e}")


# -------------------------------
# /me — информация о ключе
# -------------------------------
@api_router.message(Command("me"))
async def cmd_me(message: types.Message):
    user_id = message.from_user.id
    try:
        data = usersbox.get_me(user_id=user_id)
        if data.get("status") == "success":
            info = data.get("data", {})
            # достаём сохранённый ключ и показываем маску
            token = get_user_api(user_id)
            reply = [
                "ℹ️ Информация о ключе:",
                f"👤 ID: {info.get('id')}",
                f"📛 Имя: {info.get('name')}",
                f"💰 Баланс: {info.get('balance')}",
                f"🔑 Текущий ключ: {mask_token(token) if token else 'не задан'}"
            ]
            await safe_log(message.bot, f"User {user_id} запросил информацию о ключе")
            await message.reply("\n".join(reply))
        else:
            await safe_log(message.bot, f"User {user_id} не смог получить информацию о ключе")
            await message.reply("⚠️ Ошибка при запросе информации о ключе.")
    except Exception as e:
        await safe_log(message.bot, f"Ошибка при получении информации о ключе для user {user_id}: {e}", level="ERROR")
        await message.reply(f"❌ Ошибка: {e}")
