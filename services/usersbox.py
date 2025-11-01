import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import logging

from services.database import get_user_api
from config import config

API_HOST = "https://api.usersbox.ru"
API_BASE = f"{API_HOST}/v1"
TOKEN = None  # глобальный токен (дефолтный из config.json)

# -------------------------------
# Сессия с ретраями
# -------------------------------
session = requests.Session()
retries = Retry(
    total=3,
    backoff_factor=0.5,
    status_forcelist=[500, 502, 503, 504],
    raise_on_status=False
)
adapter = HTTPAdapter(max_retries=retries)
session.mount("https://", adapter)
session.mount("http://", adapter)


# -------------------------------
# Работа с токеном
# -------------------------------
def set_token(token: str):
    """Устанавливает глобальный токен (дефолтный)."""
    global TOKEN
    TOKEN = token


def mask_token(token: str) -> str:
    """Маскирует ключ: первые 5 и последние 5 символов."""
    if not token or len(token) <= 10:
        return token
    return f"{token[:5]}...{token[-5:]}"


def _resolve_token(user_id: int, user_token: str | None = None) -> str:
    """
    Определяет, какой токен использовать:
    1. user_token (если явно передан)
    2. токен из базы (get_user_api)
    3. глобальный TOKEN
    """
    token = user_token or get_user_api(user_id) or TOKEN
    if not token:
        raise RuntimeError("Usersbox TOKEN is not set. Call usersbox.set_token(...) first.")
    logging.info(f"[API CALL] user={user_id} token={mask_token(token)}")
    return token


def _headers(token: str):
    """Формирует заголовки с токеном."""
    return {"Authorization": token}


# -------------------------------
# Методы API
# -------------------------------
def get_me(user_id: int, user_token: str | None = None):
    """Возвращает информацию о текущем API‑ключе."""
    token = _resolve_token(user_id, user_token)
    r = session.get(f"{API_BASE}/getMe", headers=_headers(token), timeout=15, verify=True)
    r.raise_for_status()
    return r.json()


def get_balance(user_id: int, user_token: str | None = None):
    """Возвращает баланс для данного пользователя."""
    try:
        data = get_me(user_id=user_id, user_token=user_token)
        if data.get("status") == "success":
            return data.get("data", {}).get("balance")
        return None
    except Exception:
        return None


def explain_all(user_id: int, query: str, user_token: str | None = None):
    token = _resolve_token(user_id, user_token)
    r = session.get(f"{API_BASE}/explain", headers=_headers(token), params={"q": query}, timeout=15, verify=True)
    r.raise_for_status()
    return r.json()


def explain(user_id: int, query: str, user_token: str | None = None):
    return explain_all(user_id, query, user_token=user_token)


def search_all(user_id: int, query: str, user_token: str | None = None):
    token = _resolve_token(user_id, user_token)
    r = session.get(f"{API_BASE}/search", headers=_headers(token), params={"q": query}, timeout=15, verify=True)
    r.raise_for_status()
    return r.json()


def db_explain(user_id: int, database: str, collection: str, query: str, user_token: str | None = None):
    token = _resolve_token(user_id, user_token)
    r = session.get(
        f"{API_BASE}/{database}/{collection}/explain",
        headers=_headers(token),
        params={"q": query},
        timeout=15,
        verify=True
    )
    r.raise_for_status()
    return r.json()


def db_search(user_id: int, database: str, collection: str, query: str, count: int = 25, user_token: str | None = None):
    token = _resolve_token(user_id, user_token)
    r = session.get(
        f"{API_BASE}/{database}/{collection}/search",
        headers=_headers(token),
        params={"q": query, "count": count},
        timeout=20,
        verify=True
    )
    r.raise_for_status()
    data = r.json()
    fact_cost = data.get("meta", {}).get("cost", 0)
    return {"data": data, "fact_cost": fact_cost}


# -------------------------------
# Безопасный поиск
# -------------------------------
def safe_db_search(user_id: int, database: str, collection: str, query: str, count: int = 25, user_token: str | None = None):
    """
    Безопасный поиск:
    1. Сначала делает бесплатный db_explain.
    2. Если есть совпадения — вызывает платный db_search.
    3. Если совпадений нет — возвращает пустой результат.
    """
    try:
        info = db_explain(user_id, database, collection, query, user_token=user_token)
        if info.get("status") == "success" and info.get("data", {}).get("count", 0) > 0:
            return db_search(user_id, database, collection, query, count=count, user_token=user_token)
        return {"data": {"status": "success", "data": {"count": 0, "items": []}}, "fact_cost": 0}
    except Exception as e:
        return {"data": {"status": "error", "error": {"message": str(e)}}, "fact_cost": 0}
