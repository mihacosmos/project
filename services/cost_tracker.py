from services.utils import safe_log
from services.session_service import session_service


async def track_cost(
    bot,
    user_id: int,
    phone: str,
    planned_cost: float,
    fact_cost: float | None = None,
):
    """
    Считает плановую и фактическую стоимость для одного номера.
    - planned_cost: то, что мы рассчитали по формуле (например hits × тариф)
    - fact_cost: фактическая стоимость (лучше брать из meta.cost ответа db_search)
    """
    # Добавляем расходы в сессию
    session_service.add_cost(user_id, phone, planned_cost, fact_cost or 0)

    # Логируем как INFO (чтобы не схлопывалось в DEBUG)
    await safe_log(
        bot,
        f"PHONE {phone}: план={planned_cost:.3f} ₽, факт={fact_cost or 0:.3f} ₽, "
        f"разница={((fact_cost or 0) - planned_cost):+.3f} ₽",
        level="INFO"
    )


def get_session_report(user_id: int, as_dict: bool = False):
    """Возвращает отчёт по сессии (текст или словарь)"""
    return session_service.get_cost_report(user_id, as_dict)


def reset_session(user_id: int):
    """Сбрасывает сессию расходов пользователя."""
    session_service.reset_cost_session(user_id)
