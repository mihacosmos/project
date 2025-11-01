"""
Единый модуль конфигурации для всего проекта.
Загружает настройки из config.json и предоставляет их через класс Config.
"""
import json
import os
from pathlib import Path
from typing import Optional, List, Dict, Any


class Config:
    """Класс для управления конфигурацией приложения."""
    
    def __init__(self, config_path: str = "config.json"):
        self.config_path = Path(config_path)
        self._config_data = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Загружает конфигурацию из файла."""
        try:
            with open(self.config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"Конфигурационный файл {self.config_path} не найден")
        except json.JSONDecodeError as e:
            raise ValueError(f"Ошибка парсинга JSON в {self.config_path}: {e}")
    
    def reload(self):
        """Перезагружает конфигурацию из файла."""
        self._config_data = self._load_config()
    
    @property
    def bot_token(self) -> str:
        """Токен Telegram бота."""
        token = self._config_data.get("BOT_TOKEN")
        if not token:
            raise ValueError("BOT_TOKEN не найден в конфигурации")
        return token
    
    @property
    def usersbox_token(self) -> str:
        """Токен Usersbox API."""
        token = self._config_data.get("USERSBOX_TOKEN")
        if not token:
            raise ValueError("USERSBOX_TOKEN не найден в конфигурации")
        return token
    
    @property
    def log_channel_id(self) -> Optional[int]:
        """ID канала для логов."""
        return self._config_data.get("LOG_CHANNEL_ID")
    
    @property
    def table_channel_id(self) -> Optional[int]:
        """ID канала для таблиц."""
        return self._config_data.get("TABLE_CHANNEL_ID")
    
    @property
    def debug(self) -> bool:
        """Флаг отладки."""
        return self._config_data.get("DEBUG", True)
    
    @property
    def min_hits(self) -> int:
        """Минимальное количество совпадений."""
        return self._config_data.get("MIN_HITS", 7)
    
    @property
    def priority_bases(self) -> List[str]:
        """Список приоритетных баз."""
        return self._config_data.get("PRIORITY_BASES", [])
    
    @property
    def required_section(self) -> str:
        """Обязательная секция."""
        return self._config_data.get("REQUIRED_SECTION", "passport")
    
    @property
    def source_priority(self) -> Dict[str, int]:
        """Приоритеты источников."""
        return self._config_data.get("SOURCE_PRIORITY", {})
    
    @property
    def admin_id(self) -> int:
        """ID администратора."""
        return self._config_data.get("ADMIN_ID", 852639060)
    
    @property
    def admin_password(self) -> str:
        """Пароль администратора."""
        return self._config_data.get("ADMIN_PASSWORD", "Mahiko2289")
    
    @property
    def db_path(self) -> str:
        """Путь к базе данных."""
        return self._config_data.get("DB_PATH", "history.db")
    
    @property
    def max_file_size(self) -> int:
        """Максимальный размер загружаемого файла в байтах."""
        return self._config_data.get("MAX_FILE_SIZE", 10 * 1024 * 1024)  # 10MB
    
    @property
    def max_log_length(self) -> int:
        """Максимальная длина лога."""
        return self._config_data.get("MAX_LOG_LENGTH", 4000)
    
    @property
    def log_interval(self) -> int:
        """Интервал отправки логов в секундах."""
        return self._config_data.get("LOG_INTERVAL", 10)
    
    @property
    def passport_mode(self) -> bool:
        """Режим паспорта (включен/выключен)."""
        return self._config_data.get("PASSPORT_MODE", True)
    
    def get(self, key: str, default: Any = None) -> Any:
        """Получить значение по ключу с возможностью указать значение по умолчанию."""
        return self._config_data.get(key, default)


# Глобальный экземпляр конфигурации
config = Config()

# Функции для обратной совместимости
def get_config() -> Config:
    """Получить экземпляр конфигурации."""
    return config

def reload_config():
    """Перезагрузить конфигурацию."""
    config.reload()
