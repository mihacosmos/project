from aiogram import Router
from aiogram.types import Message, CallbackQuery
from aiogram import Bot
import sys
import datetime
from services.session_service import session_service

router = Router(name=__name__)

# Словарь соответствия callback_data → текст inline‑кнопок
CALLBACK_TEXTS = {
    "export_upload_file": "📂 Загрузить файл",
    "export_enter_phones": "📝 Ввести список номеров",
    "export_format:xlsx": "XLSX",
    "export_format:csv": "CSV (amo)",
    "urgent_export:start": "🚀 Быстрая выгрузка",
    "back_to_menu": "↩️ Вернуться",
}

# Словарь для reply‑кнопок (ReplyKeyboardMarkup)
REPLY_BUTTONS = {
    "Дэп 💰": "Дэп 💰",
    "🚀 Старт": "🚀 Старт",
    "История 🗄️": "История 🗄️",
    "ЭКСПОРТ ДАННЫХ": "ЭКСПОРТ ДАННЫХ",
}


def now_time() -> str:
    """Возвращает текущее время в формате HH:MM:SS"""
    return datetime.datetime.now().strftime("%H:%M:%S")


async def track_activity(bot: Bot, user_id: int, username: str, action: str):
    """
    Отслеживание действий пользователя.
    Логируем только в консоль (stdout).
    """
    if not session_service.is_activity_enabled():
        return

    uname = f"@{username}" if username else "(без username)"
    text = f"[{now_time()}] [ACTIVITY] user={user_id} {uname} → {action}"
    print(text)


@router.message()
async def log_all_messages(message: Message, bot: Bot):
    user = message.from_user
    if message.text:
        # Проверяем, не нажата ли reply‑кнопка
        if message.text in REPLY_BUTTONS:
            action = f"Reply‑кнопка: '{message.text}'"
        else:
            action = f"Сообщение: {message.text}"
    else:
        action = f"Тип: {message.content_type}"
    await track_activity(bot, user.id, user.username, action)


@router.callback_query()
async def log_all_callbacks(callback: CallbackQuery, bot: Bot):
    user = callback.from_user
    data = callback.data or "<пусто>"
    label = CALLBACK_TEXTS.get(data, "<неизвестная кнопка>")
    action = f"Inline‑кнопка: data='{data}', label='{label}'"
    await track_activity(bot, user.id, user.username, action)
    await callback.answer()


def console_listener():
    print("[INFO] Управление активити: набери 'logon' или 'logoff' в консоли")
    if session_service.is_activity_enabled():
        print("[ENABLED] Activity tracking ENABLED")
    else:
        print("[DISABLED] Activity tracking DISABLED")
    for line in sys.stdin:
        cmd = line.strip().lower()
        if cmd == "logon":
            session_service.set_activity_enabled(True)
            print("[OK] Activity tracking ENABLED")
        elif cmd == "logoff":
            session_service.set_activity_enabled(False)
            print("[DISABLED] Activity tracking DISABLED")
