"""
Единый сервис логирования для всего проекта.
Объединяет функциональность из logger_service.py и utils.py.
"""
import time
import re
from typing import Optional, Dict, Any
from aiogram import Bot

from config import config


class LoggingService:
    """Сервис для логирования с дедупликацией и ограничением длины."""
    
    def __init__(self):
        self.log_dict: Dict[str, int] = {}
        self.last_log_time: float = 0.0
        self.max_log_length = config.max_log_length
        self.log_interval = config.log_interval
        self.debug = config.debug
        self.log_channel_id = config.log_channel_id
    
    def normalize_log(self, text: str) -> str:
        """
        Нормализует текст лога для дедупликации.
        - PHONE ... оставляем как есть (чтобы не терять детализацию расходов)
        - Ошибки db_search приводим к компактному виду по коду
        - DEBUG explain схлопываем в общий тег
        """
        if text.startswith("PHONE "):
            return text  # расходы не схлопываем
        
        if text.startswith("ERROR db_search"):
            text = re.sub(r"\(.*?\)", "(...)", text)
            text = re.sub(r"https?://\S+", "<url>", text)
            if "400" in text:
                return "ERROR db_search(...): 400 Client Error"
            if "500" in text:
                return "ERROR db_search(...): 500 Server Error"
            return "ERROR db_search(...)"
        
        if text.startswith("DEBUG explain"):
            return "DEBUG explain(...)"
        
        return text
    
    async def safe_log(
        self, 
        bot: Bot, 
        text: str, 
        level: str = "INFO", 
        force_flush: bool = False
    ):
        """
        Логирование с дедупликацией и ограничением длины.
        level: "DEBUG", "INFO", "ERROR"
        - DEBUG: подробные логи (отключаются флагом DEBUG)
        - INFO: обычные информационные сообщения
        - ERROR: ошибки, всегда отправляются
        Если LOG_CHANNEL_ID не задан — выводим в stdout и возвращаемся.
        """
        # Фильтр DEBUG
        if level.upper() == "DEBUG" and not self.debug:
            return
        
        # Если нет канала логов — печатаем и выходим
        if not self.log_channel_id:
            print(f"[{level}] {text}")
            return
        
        # Ошибки отправляем сразу, без дедупликации, но с задержкой
        if level.upper() == "ERROR":
            try:
                # Добавляем небольшую задержку для избежания flood control
                import asyncio
                await asyncio.sleep(0.1)  # 100ms задержка
                for i in range(0, len(text), self.max_log_length):
                    chunk = text[i:i + self.max_log_length]
                    await bot.send_message(self.log_channel_id, f"[ERROR] {chunk}")
                    # Задержка между частями длинного сообщения
                    if i + self.max_log_length < len(text):
                        await asyncio.sleep(0.2)  # 200ms между частями
            except Exception as e:
                print("Ошибка при отправке ERROR-лога:", e)
            return
        
        # Нормализация и накопление
        norm = self.normalize_log(text)
        self.log_dict[norm] = self.log_dict.get(norm, 0) + 1
        
        now = time.time()
        if force_flush or (now - self.last_log_time >= self.log_interval):
            try:
                buffer = []
                for msg, count in self.log_dict.items():
                    if count > 1:
                        buffer.append(f"{msg} (повторилось {count} раз)")
                    else:
                        buffer.append(msg)
                
                full_text = "\n".join(buffer) if buffer else ""
                if full_text:
                    # Добавляем задержку для избежания flood control
                    import asyncio
                    await asyncio.sleep(0.1)  # 100ms задержка
                    for i in range(0, len(full_text), self.max_log_length):
                        chunk = full_text[i:i + self.max_log_length]
                        await bot.send_message(self.log_channel_id, chunk)
                        # Задержка между частями длинного сообщения
                        if i + self.max_log_length < len(full_text):
                            await asyncio.sleep(0.2)  # 200ms между частями
            
            except Exception as e:
                print("Ошибка при отправке логов:", e)
            
            self.log_dict.clear()
            self.last_log_time = now
    
    async def log_action(self, bot: Bot, user_id: int, username: Optional[str], action: str):
        """Логирует действие пользователя."""
        await self.safe_log(bot, f"User {user_id} (@{username}): {action}")


# Глобальный экземпляр сервиса логирования
logging_service = LoggingService()

# Функции для обратной совместимости
async def safe_log(bot: Bot, text: str, level: str = "INFO", force_flush: bool = False):
    """Функция для обратной совместимости."""
    await logging_service.safe_log(bot, text, level, force_flush)

async def log_action(bot: Bot, user_id: int, username: Optional[str], action: str):
    """Функция для обратной совместимости."""
    await logging_service.log_action(bot, user_id, username, action)

def normalize_log(text: str) -> str:
    """Функция для обратной совместимости."""
    return logging_service.normalize_log(text)
