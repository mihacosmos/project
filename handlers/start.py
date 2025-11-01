from aiogram import Router, types, F
from aiogram.filters import Command
from keyboards import get_main_kb
from services.utils import escape_html   # 👈 используем для экранирования
from services.logging_service import safe_log
from services.session_service import set_passport_mode, is_passport_mode_enabled

router = Router()

# -------------------------------
# Команда /start и кнопка "🚀 Старт"
# -------------------------------
@router.message(Command("start"))
@router.message(F.text == "🚀 Старт")
async def start_cmd(message: types.Message):
    text = (
        "👋 Добро пожаловать в главное меню!\n\n"
        "Доступные команды:\n"
        "💰 /dep — баланс\n"
        "🗄️ /history — последние запросы\n"
        f"🔍 /search {escape_html('<запрос>')} — поиск\n"
        f"⚙️ /api {escape_html('<токен>')} — сменить API токен\n"
        "📦 ЭКСПОРТ ДАННЫХ — кнопка в меню"
    )
    await message.answer(text, reply_markup=get_main_kb(), parse_mode="HTML")
    
    # Логируем запуск бота
    await safe_log(message.bot, f"User {message.from_user.id} запустил бота")


# -------------------------------
# Переключение режима паспорта
# -------------------------------
@router.message(F.text.regexp(r"^DOC[✅✖️]"))
async def toggle_passport_mode(message: types.Message):
    current_mode = is_passport_mode_enabled()
    new_mode = not current_mode
    set_passport_mode(new_mode)
    
    status_text = "включен" if new_mode else "выключен"
    status_emoji = "✅" if new_mode else "✖️"
    
    text = f"🔄 Режим документов {status_text}!\n\n"
    if new_mode:
        text += "📋 **Расширенный режим:**\n"
        text += "• Паспорт — абсолютный приоритет\n"
        text += "• ФИО — достаточно двух подтверждений\n"
        text += "• Полный поиск по всем базам"
    else:
        text += "👤 **Упрощенный режим:**\n"
        text += "• ФИО — основной приоритет\n"
        text += "• Паспорт — вторичен, не обязателен\n"
        text += "• Фокус на подтверждении ФИО"
    
    await message.answer(text, reply_markup=get_main_kb(), parse_mode="Markdown")
    await safe_log(message.bot, f"User {message.from_user.id} переключил режим паспорта: {status_text}")


# -------------------------------
# Обработчик кнопки API
# -------------------------------
@router.message(F.text == "API")
async def api_button_handler(message: types.Message):
    """Обработчик кнопки API - запрашивает API ключ."""
    text = (
        "🔑 **Управление API ключом**\n\n"
        "Введите ваш API ключ для Usersbox:\n"
        "• Ключ будет сохранен и привязан к вашему аккаунту\n"
        "• Используется для всех запросов к базе данных\n\n"
        "Пример: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`"
    )
    await message.answer(text, parse_mode="Markdown")
    await safe_log(message.bot, f"User {message.from_user.id} запросил смену API ключа")




print("[OK] start.router подключен")
