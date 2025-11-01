"""
Сервис для управления сессиями пользователей.
Заменяет глобальные переменные SESSION, SESSION_COSTS, ACTIVITY_ENABLED.
"""
from typing import Dict, Any, Optional
from decimal import Decimal
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class ExportSession:
    """Сессия экспорта данных пользователя."""
    phones: list[str] = field(default_factory=list)
    records: list[dict] = field(default_factory=list)
    comment: Optional[str] = None
    stop: bool = False
    created_at: datetime = field(default_factory=datetime.now)


@dataclass
class CostSession:
    """Сессия отслеживания расходов пользователя."""
    planned: Decimal = Decimal("0.0")
    real: Decimal = Decimal("0.0")
    details: list[dict] = field(default_factory=list)


class SessionService:
    """Сервис для управления сессиями пользователей."""
    
    def __init__(self):
        self.export_sessions: Dict[int, ExportSession] = {}
        self.cost_sessions: Dict[int, CostSession] = {}
        self.activity_enabled: bool = False  # По умолчанию выключен
        self.passport_mode: bool = True  # По умолчанию включен
    
    # Управление сессиями экспорта
    def create_export_session(self, user_id: int) -> ExportSession:
        """Создает новую сессию экспорта для пользователя."""
        session = ExportSession()
        self.export_sessions[user_id] = session
        return session
    
    def get_export_session(self, user_id: int) -> Optional[ExportSession]:
        """Получает сессию экспорта пользователя."""
        return self.export_sessions.get(user_id)
    
    def clear_export_session(self, user_id: int):
        """Очищает сессию экспорта пользователя."""
        if user_id in self.export_sessions:
            del self.export_sessions[user_id]
    
    def set_export_phones(self, user_id: int, phones: list[str]):
        """Устанавливает номера телефонов для экспорта."""
        session = self.get_export_session(user_id) or self.create_export_session(user_id)
        session.phones = phones
    
    def set_export_records(self, user_id: int, records: list[dict]):
        """Устанавливает записи для экспорта."""
        session = self.get_export_session(user_id) or self.create_export_session(user_id)
        session.records = records
    
    def set_export_comment(self, user_id: int, comment: str):
        """Устанавливает комментарий для экспорта."""
        session = self.get_export_session(user_id) or self.create_export_session(user_id)
        session.comment = comment
    
    def set_export_stop(self, user_id: int, stop: bool = True):
        """Устанавливает флаг остановки экспорта."""
        session = self.get_export_session(user_id) or self.create_export_session(user_id)
        session.stop = stop
    
    # Управление сессиями расходов
    def get_cost_session(self, user_id: int) -> CostSession:
        """Получает или создает сессию расходов пользователя."""
        if user_id not in self.cost_sessions:
            self.cost_sessions[user_id] = CostSession()
        return self.cost_sessions[user_id]
    
    def reset_cost_session(self, user_id: int):
        """Сбрасывает сессию расходов пользователя."""
        self.cost_sessions[user_id] = CostSession()
    
    def add_cost(self, user_id: int, phone: str, planned: float, real: float):
        """Добавляет расходы в сессию пользователя."""
        session = self.get_cost_session(user_id)
        planned_val = Decimal(str(planned)).quantize(Decimal("0.001"))
        real_val = Decimal(str(real)).quantize(Decimal("0.001"))
        
        session.planned += planned_val
        session.real += real_val
        session.details.append({
            "phone": phone,
            "planned": float(planned_val),
            "real": float(real_val)
        })
    
    def get_cost_report(self, user_id: int, as_dict: bool = False):
        """Возвращает отчет по расходам пользователя."""
        if user_id not in self.cost_sessions:
            return "Нет данных по расходам." if not as_dict else {}
        
        data = self.cost_sessions[user_id]
        if as_dict:
            return {
                "planned": float(data.planned),
                "real": float(data.real),
                "diff": float(data.real - data.planned),
                "details": data.details
            }
        
        lines = [
            f"📊 Отчёт по расходам:",
            f"План: {float(data.planned):.3f} ₽",
            f"Факт: {float(data.real):.3f} ₽",
            f"Разница: {(float(data.real) - float(data.planned)):+.3f} ₽",
            "",
            "Детали по номерам:"
        ]
        for d in data.details:
            lines.append(f"• {d['phone']}: план={d['planned']:.3f}, факт={d['real']:.3f}")
        return "\n".join(lines)
    
    # Управление активностью
    def set_activity_enabled(self, enabled: bool):
        """Устанавливает флаг отслеживания активности."""
        self.activity_enabled = enabled
    
    def is_activity_enabled(self) -> bool:
        """Проверяет, включено ли отслеживание активности."""
        return self.activity_enabled
    
    # Управление режимом паспорта
    def set_passport_mode(self, enabled: bool):
        """Устанавливает режим паспорта."""
        self.passport_mode = enabled
    
    def is_passport_mode_enabled(self) -> bool:
        """Проверяет, включен ли режим паспорта."""
        return self.passport_mode
    
    # Очистка старых сессий
    def cleanup_old_sessions(self, max_age_hours: int = 24):
        """Очищает старые сессии."""
        now = datetime.now()
        cutoff = now.timestamp() - (max_age_hours * 3600)
        
        # Очищаем старые сессии экспорта
        to_remove = []
        for user_id, session in self.export_sessions.items():
            if session.created_at.timestamp() < cutoff:
                to_remove.append(user_id)
        
        for user_id in to_remove:
            del self.export_sessions[user_id]


# Глобальный экземпляр сервиса сессий
session_service = SessionService()

# Функции для обратной совместимости
def get_export_session(user_id: int) -> Optional[ExportSession]:
    """Функция для обратной совместимости."""
    return session_service.get_export_session(user_id)

def set_export_phones(user_id: int, phones: list[str]):
    """Функция для обратной совместимости."""
    session_service.set_export_phones(user_id, phones)

def set_export_records(user_id: int, records: list[dict]):
    """Функция для обратной совместимости."""
    session_service.set_export_records(user_id, records)

def set_export_comment(user_id: int, comment: str):
    """Функция для обратной совместимости."""
    session_service.set_export_comment(user_id, comment)

def set_export_stop(user_id: int, stop: bool = True):
    """Функция для обратной совместимости."""
    session_service.set_export_stop(user_id, stop)

def get_cost_session(user_id: int) -> CostSession:
    """Функция для обратной совместимости."""
    return session_service.get_cost_session(user_id)

def reset_cost_session(user_id: int):
    """Функция для обратной совместимости."""
    session_service.reset_cost_session(user_id)

def add_cost(user_id: int, phone: str, planned: float, real: float):
    """Функция для обратной совместимости."""
    session_service.add_cost(user_id, phone, planned, real)

def get_cost_report(user_id: int, as_dict: bool = False):
    """Функция для обратной совместимости."""
    return session_service.get_cost_report(user_id, as_dict)

def set_activity_enabled(enabled: bool):
    """Функция для обратной совместимости."""
    session_service.set_activity_enabled(enabled)

def is_activity_enabled() -> bool:
    """Функция для обратной совместимости."""
    return session_service.is_activity_enabled()

def set_passport_mode(enabled: bool):
    """Функция для обратной совместимости."""
    session_service.set_passport_mode(enabled)

def is_passport_mode_enabled() -> bool:
    """Функция для обратной совместимости."""
    return session_service.is_passport_mode_enabled()
