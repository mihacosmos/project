import sqlite3
from datetime import datetime
import re
import json
from typing import Optional, List, Tuple, Dict, Any
from config import config

DB_PATH = config.db_path
# Разрешаем +7XXXXXXXXXX или 7XXXXXXXXXX
PHONE_PATTERN = re.compile(r"^\+?7\d{10}$")


def normalize_phone(phone: str) -> str:
    """
    Приводит номер к единому виду: +7XXXXXXXXXX
    """
    phone = phone.strip()
    if phone.startswith("7") and len(phone) == 11:
        return "+" + phone
    if phone.startswith("+7") and len(phone) == 12:
        return phone
    return phone


def _connect():
    """Создаёт соединение с базой с нужными настройками."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def _init_db():
    """Инициализация таблиц базы данных."""
    conn = _connect()
    cur = conn.cursor()

    # История операций
    cur.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            username TEXT,
            full_name TEXT,
            key TEXT,
            query TEXT,
            created_at TEXT,
            mode TEXT,
            source TEXT,
            cost REAL,
            preview TEXT
        )
    """)

    # Настройки пользователя (API токен и т.п.)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS user_settings (
            user_id INTEGER PRIMARY KEY,
            api_token TEXT
        )
    """)

    # Ввод номеров для экспорта
    cur.execute("""
        CREATE TABLE IF NOT EXISTS export_inputs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            source TEXT,        -- manual | file
            filename TEXT,
            phones TEXT,        -- список номеров через запятую
            created_at TEXT
        )
    """)

    # Результаты экспорта
    cur.execute("""
        CREATE TABLE IF NOT EXISTS export_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            format TEXT,        -- xlsx | csv
            phones TEXT,        -- список номеров через запятую
            records TEXT,       -- JSON с результатами
            created_at TEXT
        )
    """)

    # Данные по номерам с подтверждениями
    cur.execute("""
        CREATE TABLE IF NOT EXISTS phone_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            phone TEXT UNIQUE,  -- нормализованный номер
            fio TEXT,           -- ФИО
            passport TEXT,      -- паспортные данные
            birth_date TEXT,    -- дата рождения
            inn TEXT,           -- ИНН
            addresses TEXT,     -- JSON массив адресов
            notes TEXT,         -- JSON массив заметок
            sources TEXT,       -- JSON массив источников
            confirmations TEXT, -- JSON массив подтверждений
            fio_confirmations INTEGER DEFAULT 0,  -- количество подтверждений ФИО
            passport_confirmations INTEGER DEFAULT 0,  -- количество подтверждений паспорта
            last_updated TEXT,  -- дата последнего обновления
            created_at TEXT     -- дата создания
        )
    """)

    # Источники подтверждений для каждого поля
    cur.execute("""
        CREATE TABLE IF NOT EXISTS data_confirmations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            phone TEXT,         -- номер телефона
            field_name TEXT,    -- название поля (fio, passport, etc.)
            field_value TEXT,   -- значение поля
            source TEXT,        -- источник подтверждения
            confirmed_at TEXT,  -- дата подтверждения
            FOREIGN KEY (phone) REFERENCES phone_data(phone)
        )
    """)

    # Индексы для ускорения выборок
    cur.execute("CREATE INDEX IF NOT EXISTS idx_history_user ON history(user_id)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_history_key ON history(key)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_history_created ON history(created_at)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_history_mode ON history(mode)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_history_source ON history(source)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_export_inputs_user ON export_inputs(user_id)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_export_results_user ON export_results(user_id)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_phone_data_phone ON phone_data(phone)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_phone_data_updated ON phone_data(last_updated)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_data_confirmations_phone ON data_confirmations(phone)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_data_confirmations_field ON data_confirmations(field_name)")

    conn.commit()
    conn.close()


_init_db()


def _detect_key(query: str) -> str:
    """Определяет ключ для группировки истории (номер телефона или ФИО)."""
    q = (query or "").strip()
    if PHONE_PATTERN.match(q):
        return normalize_phone(q)
    if len(q.split()) >= 2:
        return q.title()
    return q


def save_history(
    user_id: int,
    query: str,
    mode: str = "",
    source: str = "",
    cost: float = 0.0,
    preview: str = "",
    key: Optional[str] = None,
    username: Optional[str] = None,
    full_name: Optional[str] = None,
) -> None:
    """Сохраняет запись в историю действий пользователя."""
    if key is None:
        key = _detect_key(query)
    created = datetime.now().isoformat(timespec="seconds")
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO history (user_id, username, full_name, key, query, created_at, mode, source, cost, preview)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (user_id, username, full_name, key, query, created, mode, source, cost, preview))
        conn.commit()


def get_history(user_id: int, limit: int = 10) -> List[Tuple]:
    """Возвращает последние записи истории пользователя."""
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT query, created_at, mode, source, cost, preview, key
            FROM history
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT ?
        """, (user_id, limit))
        rows = cur.fetchall()
    return rows


def get_history_grouped(user_id: int) -> List[Tuple]:
    """Возвращает сгруппированную историю по ключам (папкам)."""
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT key, COUNT(*), MAX(created_at)
            FROM history
            WHERE user_id = ?
            GROUP BY key
            ORDER BY MAX(created_at) DESC
        """, (user_id,))
        rows = cur.fetchall()
    return rows


def get_history_by_key(user_id: int, key: str) -> List[Tuple]:
    """Возвращает историю по конкретному ключу (папке)."""
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT query, created_at, mode, source, cost, preview
            FROM history
            WHERE user_id = ? AND key = ?
            ORDER BY id DESC
        """, (user_id, key))
        rows = cur.fetchall()
    return rows


def get_all_users() -> List[Tuple[int, Optional[str], Optional[str]]]:
    """Возвращает список всех пользователей, которые есть в истории."""
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute("SELECT DISTINCT user_id, username, full_name FROM history")
        rows = cur.fetchall()
    return rows


def get_user_keys(user_id: int) -> List[Tuple]:
    """Возвращает список ключей (папок) пользователя."""
    return get_history_grouped(user_id)


# -------------------------------
# Настройки пользователя (API токен)
# -------------------------------

def set_user_api(user_id: int, token: str) -> None:
    """Сохраняет или обновляет API токен пользователя."""
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO user_settings (user_id, api_token)
            VALUES (?, ?)
            ON CONFLICT(user_id) DO UPDATE SET api_token=excluded.api_token
        """, (user_id, token))
        conn.commit()


def get_user_api(user_id: int) -> Optional[str]:
    """Возвращает API токен пользователя, если он сохранён."""
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute("SELECT api_token FROM user_settings WHERE user_id = ?", (user_id,))
        row = cur.fetchone()
    return row[0] if row else None


# -------------------------------
# Экспорт: ввод и результаты
# -------------------------------

def save_export_input(user_id: int, phones: List[str], source: str, filename: Optional[str] = None) -> None:
    """Сохраняет исходный ввод номеров пользователя."""
    created = datetime.now().isoformat(timespec="seconds")
    phones_norm = [normalize_phone(p) for p in phones]
    phones_str = ",".join(phones_norm)
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO export_inputs (user_id, source, filename, phones, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (user_id, source, filename, phones_str, created))
        conn.commit()


def save_export_results(user_id: int, phones: List[str], records: List[Dict[str, Any]], format: str) -> None:
    """Сохраняет результаты экспорта (агрегации)."""
    created = datetime.now().isoformat(timespec="seconds")
    phones_norm = [normalize_phone(p) for p in phones]
    phones_str = ",".join(phones_norm)
    records_json = json.dumps(records, ensure_ascii=False)
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO export_results (user_id, format, phones, records, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (user_id, format, phones_str, records_json, created))
        conn.commit()


# -------------------------------
# Данные по номерам с подтверждениями
# -------------------------------

def get_phone_data(phone: str) -> Optional[Dict[str, Any]]:
    """Получает данные по номеру телефона из базы."""
    phone_norm = normalize_phone(phone)
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT fio, passport, birth_date, inn, addresses, notes, sources, 
                   confirmations, fio_confirmations, passport_confirmations, 
                   last_updated, created_at
            FROM phone_data 
            WHERE phone = ?
        """, (phone_norm,))
        row = cur.fetchone()
    
    if not row:
        return None
    
    return {
        "phone": phone_norm,
        "fio": row[0],
        "passport": row[1],
        "birth_date": row[2],
        "inn": row[3],
        "addresses": json.loads(row[4]) if row[4] else [],
        "notes": json.loads(row[5]) if row[5] else [],
        "sources": json.loads(row[6]) if row[6] else [],
        "confirmations": json.loads(row[7]) if row[7] else [],
        "fio_confirmations": row[8],
        "passport_confirmations": row[9],
        "last_updated": row[10],
        "created_at": row[11]
    }


def save_phone_data(phone: str, data: Dict[str, Any]) -> None:
    """Сохраняет или обновляет данные по номеру телефона."""
    phone_norm = normalize_phone(phone)
    now = datetime.now().isoformat(timespec="seconds")
    
    with _connect() as conn:
        cur = conn.cursor()
        
        # Проверяем, существует ли запись
        cur.execute("SELECT id FROM phone_data WHERE phone = ?", (phone_norm,))
        exists = cur.fetchone() is not None
        
        if exists:
            # Обновляем существующую запись
            cur.execute("""
                UPDATE phone_data SET
                    fio = ?, passport = ?, birth_date = ?, inn = ?,
                    addresses = ?, notes = ?, sources = ?, confirmations = ?,
                    fio_confirmations = ?, passport_confirmations = ?,
                    last_updated = ?
                WHERE phone = ?
            """, (
                data.get("fio"),
                data.get("passport"),
                data.get("birth_date"),
                data.get("inn"),
                json.dumps(data.get("addresses", []), ensure_ascii=False),
                json.dumps(data.get("notes", []), ensure_ascii=False),
                json.dumps(data.get("sources", []), ensure_ascii=False),
                json.dumps(data.get("confirmations", []), ensure_ascii=False),
                data.get("fio_confirmations", 0),
                data.get("passport_confirmations", 0),
                now,
                phone_norm
            ))
        else:
            # Создаем новую запись
            cur.execute("""
                INSERT INTO phone_data (
                    phone, fio, passport, birth_date, inn,
                    addresses, notes, sources, confirmations,
                    fio_confirmations, passport_confirmations,
                    last_updated, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                phone_norm,
                data.get("fio"),
                data.get("passport"),
                data.get("birth_date"),
                data.get("inn"),
                json.dumps(data.get("addresses", []), ensure_ascii=False),
                json.dumps(data.get("notes", []), ensure_ascii=False),
                json.dumps(data.get("sources", []), ensure_ascii=False),
                json.dumps(data.get("confirmations", []), ensure_ascii=False),
                data.get("fio_confirmations", 0),
                data.get("passport_confirmations", 0),
                now,
                now
            ))
        
        conn.commit()


def add_data_confirmation(phone: str, field_name: str, field_value: str, source: str) -> None:
    """Добавляет подтверждение для конкретного поля."""
    phone_norm = normalize_phone(phone)
    now = datetime.now().isoformat(timespec="seconds")
    
    with _connect() as conn:
        cur = conn.cursor()
        
        # Проверяем, есть ли уже такое подтверждение
        cur.execute("""
            SELECT id FROM data_confirmations 
            WHERE phone = ? AND field_name = ? AND field_value = ? AND source = ?
        """, (phone_norm, field_name, field_value, source))
        
        if not cur.fetchone():
            # Добавляем новое подтверждение
            cur.execute("""
                INSERT INTO data_confirmations (phone, field_name, field_value, source, confirmed_at)
                VALUES (?, ?, ?, ?, ?)
            """, (phone_norm, field_name, field_value, source, now))
            
            # Обновляем счетчики подтверждений в phone_data
            if field_name == "fio":
                cur.execute("""
                    UPDATE phone_data SET fio_confirmations = fio_confirmations + 1
                    WHERE phone = ?
                """, (phone_norm,))
            elif field_name == "passport":
                cur.execute("""
                    UPDATE phone_data SET passport_confirmations = passport_confirmations + 1
                    WHERE phone = ?
                """, (phone_norm,))
            
            conn.commit()


def get_data_confirmations(phone: str, field_name: str = None) -> List[Dict[str, Any]]:
    """Получает подтверждения для номера (опционально для конкретного поля)."""
    phone_norm = normalize_phone(phone)
    
    with _connect() as conn:
        cur = conn.cursor()
        
        if field_name:
            cur.execute("""
                SELECT field_name, field_value, source, confirmed_at
                FROM data_confirmations 
                WHERE phone = ? AND field_name = ?
                ORDER BY confirmed_at DESC
            """, (phone_norm, field_name))
        else:
            cur.execute("""
                SELECT field_name, field_value, source, confirmed_at
                FROM data_confirmations 
                WHERE phone = ?
                ORDER BY field_name, confirmed_at DESC
            """, (phone_norm,))
        
        rows = cur.fetchall()
    
    return [
        {
            "field_name": row[0],
            "field_value": row[1],
            "source": row[2],
            "confirmed_at": row[3]
        }
        for row in rows
    ]


def is_data_complete(phone: str, passport_mode: bool = True) -> Dict[str, bool]:
    """Проверяет полноту данных для номера с учетом режима паспорта."""
    data = get_phone_data(phone)
    if not data:
        return {"complete": False, "has_fio": False, "has_passport": False, "fio_confirmed": False, "passport_confirmed": False}
    
    has_fio = bool(data.get("fio") and data["fio"] != "No Name :[")
    has_passport = bool(data.get("passport"))
    fio_confirmed = data.get("fio_confirmations", 0) >= 2
    passport_confirmed = data.get("passport_confirmations", 0) >= 1
    
    # Логика полноты зависит от режима паспорта
    if passport_mode:
        # Расширенный режим: паспорт ИЛИ ФИО с 2 подтверждениями
        complete = has_passport or (has_fio and fio_confirmed)
    else:
        # Упрощенный режим: только ФИО с 2 подтверждениями
        complete = has_fio and fio_confirmed
    
    return {
        "complete": complete,
        "has_fio": has_fio,
        "has_passport": has_passport,
        "fio_confirmed": fio_confirmed,
        "passport_confirmed": passport_confirmed
    }


def get_export_dates(user_id: int) -> List[Tuple[str, int]]:
    """Возвращает даты экспорта с количеством номеров."""
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT DATE(created_at) as export_date, phones
            FROM export_inputs 
            WHERE user_id = ? AND phones IS NOT NULL AND phones != ''
            ORDER BY created_at DESC
        """, (user_id,))
        rows = cur.fetchall()
    
    # Подсчитываем уникальные номера по датам
    date_counts = {}
    for date, phones_str in rows:
        if phones_str:
            phones = [p.strip() for p in phones_str.split(',') if p.strip()]
            if date not in date_counts:
                date_counts[date] = set()
            date_counts[date].update(phones)
    
    # Возвращаем список с количеством уникальных номеров
    result = [(date, len(phones)) for date, phones in date_counts.items()]
    result.sort(key=lambda x: x[0], reverse=True)  # Сортируем по дате (новые сначала)
    return result


def get_phones_by_date(user_id: int, export_date: str) -> List[Tuple[str, int]]:
    """Возвращает номера телефонов для конкретной даты экспорта."""
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT phones, created_at
            FROM export_inputs 
            WHERE user_id = ? AND DATE(created_at) = ?
            ORDER BY created_at DESC
        """, (user_id, export_date))
        rows = cur.fetchall()
    
    result = []
    for phones_str, created_at in rows:
        phones = phones_str.split(",") if phones_str else []
        for phone in phones:
            phone = phone.strip()
            if phone:
                result.append((phone, 1))  # 1 - количество записей для номера
    
    return result


def find_phone_in_history(phone: str, user_id: int) -> Optional[Dict[str, Any]]:
    """Ищет номер в истории и возвращает данные если найдены."""
    phone_norm = normalize_phone(phone)
    
    with _connect() as conn:
        cur = conn.cursor()
        # Ищем в истории по ключу (нормализованный номер)
        cur.execute("""
            SELECT query, created_at, mode, source, cost, preview
            FROM history 
            WHERE user_id = ? AND key = ?
            ORDER BY created_at DESC
            LIMIT 1
        """, (user_id, phone_norm))
        row = cur.fetchone()
    
    if not row:
        return None
    
    return {
        "phone": phone_norm,
        "query": row[0],
        "created_at": row[1],
        "mode": row[2],
        "source": row[3],
        "cost": row[4],
        "preview": row[5],
        "found_in": "history"
    }


def check_database_availability(phone: str, database: str, collection: str) -> bool:
    """Проверяет, есть ли данные по номеру в указанной базе/коллекции в локальной БД."""
    try:
        phone_norm = normalize_phone(phone)
        source_key = f"{database}/{collection}"
        
        with _connect() as conn:
            cur = conn.cursor()
            
            # Проверяем в истории
            cur.execute("""
                SELECT COUNT(*) FROM history 
                WHERE key = ? AND source = ?
            """, (phone_norm, source_key))
            history_count = cur.fetchone()[0]
            
            # Проверяем в подтверждениях данных
            cur.execute("""
                SELECT COUNT(*) FROM data_confirmations 
                WHERE phone = ? AND source = ?
            """, (phone_norm, source_key))
            confirmations_count = cur.fetchone()[0]
            
            result = history_count > 0 or confirmations_count > 0
            print(f"[DEBUG] check_database_availability: phone={phone_norm}, source={source_key}, history={history_count}, confirmations={confirmations_count}, result={result}")
            return result
    except Exception as e:
        print(f"[ERROR] check_database_availability failed: {e}")
        return False
