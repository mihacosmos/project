from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_main_kb():
    """Создает главную клавиатуру с учетом текущего режима паспорта."""
    from services.session_service import is_passport_mode_enabled
    
    passport_status = "✅" if is_passport_mode_enabled() else "✖️"
    
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="Дэп 💰"),
                KeyboardButton(text="🚀 Старт")
            ],
            [
                KeyboardButton(text="История 🗄️"),
                KeyboardButton(text="API")
            ],
            [
                KeyboardButton(text="📦 ЭКСПОРТ ДАННЫХ"),
                KeyboardButton(text=f"DOC{passport_status}")
            ]
        ],
        resize_keyboard=True,
        one_time_keyboard=False,
        input_field_placeholder="Выберите действие 👇"
    )

# Для обратной совместимости
main_kb = get_main_kb()
