from aiogram import Router
from aiogram.types import Message, CallbackQuery
from services.logging_service import log_action

router = Router(name=__name__)

# Логируем все текстовые сообщения
@router.message()
async def log_any_message(msg: Message, bot):
    await log_action(bot, msg.from_user.id, msg.from_user.username, msg.text)

# Логируем все нажатия inline-кнопок
@router.callback_query()
async def log_any_button(callback: CallbackQuery, bot):
    user = callback.from_user
    await log_action(bot, user.id, user.username, f"Нажал inline-кнопку: {callback.data}")
    await callback.answer()
