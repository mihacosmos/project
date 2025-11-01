import json
from pathlib import Path
from data.FIELD_MAP import FIELD_MAP
from services.utils import escape_html

# Загружаем все схемы один раз
SCHEMAS_PATH = Path(__file__).parent.parent / "data" / "all_schemas.json"
with open(SCHEMAS_PATH, "r", encoding="utf-8") as f:
    ALL_SCHEMAS = json.load(f)

# Все возможные варианты паспортных ключей
PASSPORT_KEYS = [
    "passport", "document_number", "document", "doc_num",
    "passport_number", "passport_serie",
    "passport_given", "passport_info",
    "passport_issue", "passport_issue_date",
    "passport_issued_date", "passport_issued_on",
    "passport_date", "passport_expire_date",
    "passport_expires_on", "passport_expiry_date",
    "pasport_number", "pasport_serie", "new_pasport_number",
    "document_serie", "document_series", "document_series_number",
    "documentseries", "documet_number",
    "name_document", "reg_document",
    "register_doc_number", "register_doc_serie",
    "post_passport_bc",
    "new_passport_given_by", "new_passport_issued_at",
    "old_passport_given_by", "old_passport_issued_at",
    "series", "number"
]

def extract_passport(doc: dict) -> str | None:
    """Извлекает паспортные данные из документа по всем возможным ключам"""
    for key in PASSPORT_KEYS:
        if key in doc and doc[key]:
            return str(doc[key]).strip()
    # серия + номер вместе
    if "series" in doc and "number" in doc:
        return f"{doc['series']} {doc['number']}".strip()
    return None


def get_schema(db: str, collection: str):
    """Возвращает список полей для конкретной базы из all_schemas.json"""
    return ALL_SCHEMAS.get(f"{db}/{collection}", [])


def _stringify_value(val):
    """Аккуратно превращает значение в строку"""
    if val is None:
        return ""
    if isinstance(val, dict):
        return "; ".join(f"{k}={v}" for k, v in val.items())
    if isinstance(val, list):
        return "; ".join(str(x) for x in val)
    return str(val)


def format_document(doc: dict, db: str = None, collection: str = None) -> str:
    """
    Форматирует документ для вывода в чат.
    Если переданы db/collection, то порядок и набор полей берём из схемы.
    Все значения экранируются для безопасного использования в parse_mode=HTML.
    """
    lines = []
    schema_fields = get_schema(db, collection) if db and collection else list(doc.keys())

    # Сначала выводим поля из схемы (в правильном порядке)
    for key in schema_fields:
        if key not in doc:
            continue
        value = doc[key]
        if value in (None, "", []):
            continue
        emoji, label = FIELD_MAP.get(key, ("🔹", key))
        safe_label = escape_html(str(label))
        safe_value = escape_html(_stringify_value(value))
        lines.append(f"{emoji} {safe_label}: {safe_value}")

    # Потом добавляем все остальные поля, которых нет в схеме
    for key, value in doc.items():
        if key in schema_fields or value in (None, "", []):
            continue
        emoji, label = FIELD_MAP.get(key, ("🔹", key))
        safe_label = escape_html(str(label))
        safe_value = escape_html(_stringify_value(value))
        lines.append(f"{emoji} {safe_label}: {safe_value}")

    # Отдельно добавляем нормализованный паспорт (если найден)
    passport_val = extract_passport(doc)
    if passport_val:
        lines.insert(0, f"🛂 Паспорт: {escape_html(passport_val)}")

    return "\n".join(lines)
