import asyncio
import logging
import threading
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage

from handlers import setup_routers, activity, api
from services import usersbox
from config import config

# -------------------------------
# Настройка логов
# -------------------------------
def mask_token(token: str) -> str:
    """Маскирует ключ: первые 5 и последние 5 символов"""
    if not token or len(token) <= 10:
        return token
    return f"{token[:5]}...{token[-5:]}"

logging.basicConfig(level=logging.INFO)
logging.getLogger("aiogram.event").setLevel(logging.WARNING)

# -------------------------------
# Конфиг
# -------------------------------
BOT_TOKEN = config.bot_token
USERSBOX_TOKEN = config.usersbox_token

# дефолтный токен для usersbox
usersbox.set_token(USERSBOX_TOKEN)

# -------------------------------
# Бот и диспетчер
# -------------------------------
bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)
dp = Dispatcher(storage=MemoryStorage())

# -------------------------------
# Подключаем все роутеры
# -------------------------------
setup_routers(dp)

# -------------------------------
# Main
# -------------------------------
async def main():
    print("[BOT] Бот запущен и готов к работе...")
    print("[INFO] Управление активити: в консоли набери 'logon' или 'logoff'")
    print("[DISABLED] Activity tracking DISABLED (по умолчанию)")
    await dp.start_polling(bot)

if __name__ == "__main__":
    threading.Thread(target=activity.console_listener, daemon=True).start()
    asyncio.run(main())
