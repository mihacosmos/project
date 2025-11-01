from typing import List, Dict, Any
from openpyxl import Workbook
import csv
import io
import json
from collections import Counter
from services.utils import escape_html
from data.FIELD_MAP import FIELD_MAP
from config import config

# Приоритет источников
SOURCE_PRIORITY = config.source_priority

# Список приоритетных баз
PRIORITY_BASES = set(config.priority_bases)


def normalize_phone_for_export(phone: str) -> str:
    phone = str(phone).strip()
    if phone.startswith("+7"):
        return "7" + phone[2:]
    if phone.startswith("7") and len(phone) == 11:
        return phone
    return phone


def filter_technical_keys(doc: Dict[str, Any]) -> Dict[str, Any]:
    """Фильтрует служебные поля из документа."""
    technical_keys = {
        "_score", "$oid", "ObjectId", "_id", "id", "_index", "_type",
        "_source", "_version", "_seq_no", "_primary_term", "_shard",
        "_node", "_explanation", "_ignored", "_routing", "_parent",
        "_timestamp", "_ttl", "_field_names", "_uid", "_meta"
    }
    
    filtered = {}
    for key, value in doc.items():
        # Пропускаем служебные ключи
        if key in technical_keys:
            continue
        # Пропускаем ключи, начинающиеся с _
        if key.startswith("_"):
            continue
        # Пропускаем пустые значения
        if value in (None, "", [], {}):
            continue
        filtered[key] = value
    
    return filtered


def parse_doc(doc: Dict[str, Any], source: str) -> Dict[str, Any]:
    # Фильтруем служебные поля
    doc = filter_technical_keys(doc)
    
    fio, passport, birth_date, inn, addresses, notes = None, None, None, None, [], []

    # ФИО
    if "full_name" in doc:
        if isinstance(doc["full_name"], list) and doc["full_name"]:
            fio = str(doc["full_name"][0]).strip()
        elif isinstance(doc["full_name"], str):
            fio = doc["full_name"].strip() or None
    elif any(k in doc for k in ("surname", "name", "middle_name")):
        fio = " ".join(filter(None, [
            doc.get("surname"), doc.get("name"), doc.get("middle_name")
        ])).strip() or None
    elif any(k in doc for k in ("last_name", "first_name", "middle_name")):
        fio = " ".join(filter(None, [
            doc.get("last_name"), doc.get("first_name"), doc.get("middle_name")
        ])).strip() or None

    # Паспорт
    passport = doc.get("passport") or doc.get("document_number") or doc.get("document")

    # Дата рождения
    birth_date = doc.get("birth_date")

    # ИНН
    if isinstance(doc.get("inn"), str):
        inn = doc.get("inn")
    elif isinstance(doc.get("inn"), dict):
        inn = doc["inn"].get("inn")
        if doc["inn"].get("inn_region"):
            emoji, label = FIELD_MAP.get("inn_region", ("🏢", "Регион"))
            notes.append(f"{emoji} {label}: {doc['inn']['inn_region']}")

    # Адреса
    if "addresses" in doc and isinstance(doc["addresses"], list):
        addresses.extend(doc["addresses"])
    if isinstance(doc.get("address"), str):
        addresses.append(doc["address"])
    elif isinstance(doc.get("address"), dict):
        for _, v in doc["address"].items():
            if isinstance(v, dict):
                addr_str = ", ".join(filter(None, [
                    v.get("region"),
                    v.get("district"),
                    v.get("address"),
                    v.get("flat")
                ]))
                if addr_str:
                    addresses.append(addr_str)
            elif isinstance(v, str):
                addresses.append(v)
    if isinstance(doc.get("address_fact"), str):
        addresses.append(doc["address_fact"])
    if isinstance(doc.get("actual_address"), str):
        addresses.append(doc["actual_address"])
    if isinstance(doc.get("permanent_address"), str):
        addresses.append(doc["permanent_address"])

    # Emails
    emails_val = doc.get("emails") or doc.get("email")
    if emails_val:
        if isinstance(emails_val, list):
            for e in emails_val:
                if e:
                    emoji, label = FIELD_MAP.get("email", ("📧", "Email"))
                    notes.append(f"{emoji} {label}: {e}")
        else:
            emoji, label = FIELD_MAP.get("email", ("📧", "Email"))
            notes.append(f"{emoji} {label}: {emails_val}")

    # Остальные поля → заметки
    skip_keys = {"full_name", "surname", "name", "middle_name", "last_name", "first_name",
                 "passport", "document", "document_number", "documents",
                 "birth_date", "inn", "addresses", "address", "address_fact",
                 "actual_address", "permanent_address",
                 "phones", "phone", "emails", "email",
                 # Служебные поля
                 "_score", "$oid", "ObjectId", "_id", "id", "_index", "_type",
                 "_source", "_version", "_seq_no", "_primary_term", "_shard",
                 "_node", "_explanation", "_ignored", "_routing", "_parent",
                 "_timestamp", "_ttl", "_field_names", "_uid", "_meta"}
    for k, v in doc.items():
        if k in skip_keys or v in (None, "", []) or k.startswith("_"):
            continue
        if isinstance(v, (dict, list)):
            v = json.dumps(v, ensure_ascii=False)
        if isinstance(v, str) and len(v) > 200:
            v = v[:200] + "..."
        emoji, label = FIELD_MAP.get(k, ("🔹", k))
        notes.append(f"{emoji} {label}: {v}")

    return {
        "fio": fio,
        "birth_date": birth_date,
        "passport": passport,
        "inn": inn,
        "addresses": [str(a) for a in addresses if a],
        "notes": [str(n) for n in notes if n],
        "source": source
    }


def aggregate_personal_data(docs: List[Dict[str, Any]], phone: str = None, passport_mode: bool = True) -> Dict[str, Any]:
    fio_counter = Counter()
    result = {
        "phone": normalize_phone_for_export(phone) if phone else "",
        "fio": "",
        "passport": "",
        "birth_date": "",
        "inn": "",
        "addresses": [],
        "notes": [],
        "sources": [],
        "confirmations": []
    }

    def _prio(src: str) -> int:
        return SOURCE_PRIORITY.get(src, 50)

    possible_bases = set()

    for doc in sorted(docs, key=lambda d: _prio(d["source"])):
        src = doc["source"]

        # если база не приоритетная → учитываем как "возможность",
        # но всё равно собираем вспомогательные данные (адреса/заметки/источники)
        if PRIORITY_BASES and src not in PRIORITY_BASES:
            possible_bases.add(src)
            parsed_np = parse_doc(doc["data"], src)
            # Только вспомогательная информация
            result["sources"].append(parsed_np["source"])
            result["notes"].extend(parsed_np["notes"])
            result["addresses"].extend(parsed_np["addresses"])
            continue

        parsed = parse_doc(doc["data"], src)
        result["sources"].append(parsed["source"])

        # 1. Паспорт — абсолютный приоритет (только в расширенном режиме)
        if passport_mode and parsed.get("passport"):
            result["passport"] = parsed["passport"]
            result["fio"] = parsed.get("fio") or result["fio"] or "No Name :["
            result["birth_date"] = parsed.get("birth_date") or result["birth_date"]
            result["inn"] = parsed.get("inn") or result["inn"]
            result["notes"].extend(parsed["notes"])
            result["addresses"].extend(parsed["addresses"])
            result["confirmations"].append("🛂 Паспорт найден")
            break

        # 2. ФИО — считаем подтверждения
        fio_val = parsed.get("fio")
        if fio_val:
            fio_counter[fio_val.strip()] += 1
            if fio_counter[fio_val.strip()] >= 2:
                result["fio"] = fio_val.strip()
                result["confirmations"].append("👤 ФИО подтверждено (2 источника)")
                result["birth_date"] = parsed.get("birth_date") or result["birth_date"]
                result["inn"] = parsed.get("inn") or result["inn"]
                result["notes"].extend(parsed["notes"])
                result["addresses"].extend(parsed["addresses"])
                break
            if not result["fio"]:
                result["fio"] = fio_val.strip()

        # 3. Остальные данные
        if not result["birth_date"] and parsed.get("birth_date"):
            result["birth_date"] = parsed["birth_date"]
        if not result["inn"] and parsed.get("inn"):
            result["inn"] = parsed["inn"]

        result["notes"].extend(parsed["notes"])
        result["addresses"].extend(parsed["addresses"])

    # Если ФИО так и не найдено
    if not result["fio"]:
        result["fio"] = "No Name :["
        if possible_bases:
            result["confirmations"].append(f"[INFO] Есть возможность в {len(possible_bases)} базах")

    # Убираем дубликаты
    result["sources"] = list(dict.fromkeys(result["sources"]))
    result["notes"] = [n for n in result["notes"] if n]
    result["addresses"] = list(dict.fromkeys(result["addresses"]))

    return result


def export_to_excel(records: List[Dict[str, Any]]) -> Workbook:
    """Экспортирует записи в Excel файл с обработкой ошибок."""
    try:
        wb = Workbook()
        ws = wb.active
        ws.title = "Данные"

        headers = ["Номер", "ФИО", "Паспорт", "Дата рождения", "ИНН",
                   "Адреса", "Заметки", "Источники", "Подтверждения", "Статус"]
        ws.append(headers)

        for rec in records:
            try:
                # Определяем статус данных
                status = "❌ Неполные"
                if rec.get("passport"):
                    status = "✅ Полные (паспорт)"
                elif rec.get("fio") and rec.get("fio") != "No Name :[" and rec.get("fio_confirmations", 0) >= 2:
                    status = "✅ Полные (ФИО подтверждено)"
                elif rec.get("fio") and rec.get("fio") != "No Name :[":
                    status = "⚠️ Частичные (ФИО без подтверждения)"
                
                ws.append([
                    rec.get("phone", ""),
                    rec.get("fio", ""),
                    rec.get("passport", ""),
                    rec.get("birth_date", ""),
                    rec.get("inn", ""),
                    "; ".join(rec.get("addresses", [])),
                    " | ".join(str(n) for n in rec.get("notes", [])),
                    "; ".join(rec.get("sources", [])),
                    " | ".join(rec.get("confirmations", [])),
                    status
                ])
            except Exception as e:
                # Логируем ошибку, но продолжаем обработку
                print(f"Ошибка при добавлении записи в Excel: {e}")
                continue

        return wb
    except Exception as e:
        raise RuntimeError(f"Ошибка при создании Excel файла: {e}")


def export_to_csv_amo(records: List[Dict[str, Any]], comment: str = None) -> io.BytesIO:
    """
    Экспортирует записи в CSV (amoCRM-совместимый формат).
    Если передан comment — добавляет колонку "Основной источник".
    Возвращает BytesIO, готовый к отправке.
    """
    try:
        text_buf = io.StringIO()
        writer = csv.writer(text_buf, delimiter=";", lineterminator="\r\n", quoting=csv.QUOTE_MINIMAL)

        headers = []
        if comment:
            headers.append("Основной источник")
        headers += ["Номер", "ФИО", "Паспорт", "Дата рождения", "ИНН",
                    "Адреса", "Заметки", "Источники", "Подтверждения", "Статус"]
        writer.writerow(headers)

        for rec in records:
            try:
                row = []
                if comment:
                    row.append(comment)
                # Определяем статус данных
                status = "❌ Неполные"
                if rec.get("passport"):
                    status = "✅ Полные (паспорт)"
                elif rec.get("fio") and rec.get("fio") != "No Name :[" and rec.get("fio_confirmations", 0) >= 2:
                    status = "✅ Полные (ФИО подтверждено)"
                elif rec.get("fio") and rec.get("fio") != "No Name :[":
                    status = "⚠️ Частичные (ФИО без подтверждения)"
                
                row += [
                    rec.get("phone", ""),
                    rec.get("fio", ""),
                    rec.get("passport", ""),
                    rec.get("birth_date", ""),
                    rec.get("inn", ""),
                    "; ".join(rec.get("addresses", [])),
                    " | ".join(str(n) for n in rec.get("notes", [])),
                    "; ".join(rec.get("sources", [])),
                    " | ".join(rec.get("confirmations", [])),
                    status
                ]
                writer.writerow(row)
            except Exception as e:
                # Логируем ошибку, но продолжаем обработку
                print(f"Ошибка при добавлении записи в CSV: {e}")
                continue

        # перекодируем в байты с BOM
        data = text_buf.getvalue().encode("utf-8-sig")
        buf = io.BytesIO(data)
        buf.seek(0)
        return buf
    except Exception as e:
        raise RuntimeError(f"Ошибка при создании CSV файла: {e}")


def format_record_text(rec: Dict[str, Any], phone: str = None) -> str:
    """Форматирует запись для отправки в чат: красиво выводит основные поля, заметки и подтверждения."""
    lines = []
    
    # Заголовок с номером
    phone_display = rec.get("phone") or phone
    if phone_display:
        lines.append(f"📞 {escape_html(phone_display)}")
    
    # Основные данные
    if rec.get("fio"):
        lines.append(f"   ├─ 👤 ФИО: {escape_html(rec['fio'])}")
    if rec.get("passport"):
        lines.append(f"   ├─ 🛂 Паспорт: {escape_html(rec['passport'])}")
    if rec.get("birth_date"):
        lines.append(f"   ├─ 🎂 Дата рождения: {escape_html(rec['birth_date'])}")
    if rec.get("inn"):
        lines.append(f"   ├─ 🧾 ИНН: {escape_html(rec['inn'])}")
    
    # Адреса
    if rec.get("addresses"):
        safe_addresses = [escape_html(str(a)) for a in rec["addresses"] if a]
        if safe_addresses:
            lines.append(f"   ├─ 🏠 Адреса: {'; '.join(safe_addresses)}")
    
    # Заметки
    if rec.get("notes"):
        safe_notes = [escape_html(str(n)) for n in rec["notes"] if n]
        if safe_notes:
            lines.append(f"   ├─ 📝 Заметки: {' | '.join(safe_notes)}")
    
    # Источники
    if rec.get("sources"):
        safe_sources = [escape_html(str(s)) for s in rec["sources"] if s]
        if safe_sources:
            lines.append(f"   ├─ 📂 Источники: {'; '.join(safe_sources)}")
    
    # Подтверждения
    if rec.get("confirmations"):
        safe_conf = [escape_html(str(c)) for c in rec["confirmations"] if c]
        if safe_conf:
            lines.append(f"   └─ ✅ Подтверждения: {' | '.join(safe_conf)}")
    
    # Если нет данных
    if len(lines) == 1:  # только номер
        lines.append("   └─ ❌ Данные не найдены")

    return "\n".join(lines)


def format_record_tree(rec: Dict[str, Any], phone: str = None) -> str:
    """Форматирует запись в древовидном виде с эмодзи-навигацией."""
    lines = []
    
    # Заголовок с номером
    phone_display = rec.get("phone") or phone
    if phone_display:
        lines.append(f"▶ 📞 {escape_html(phone_display)}")
    
    # Основные данные
    if rec.get("fio"):
        lines.append(f"   ├─ 👤 ФИО: {escape_html(rec['fio'])}")
    if rec.get("passport"):
        lines.append(f"   ├─ 🛂 Паспорт: {escape_html(rec['passport'])}")
    if rec.get("birth_date"):
        lines.append(f"   ├─ 🎂 Дата рождения: {escape_html(rec['birth_date'])}")
    if rec.get("inn"):
        lines.append(f"   ├─ 🧾 ИНН: {escape_html(rec['inn'])}")
    
    # Адреса
    if rec.get("addresses"):
        safe_addresses = [escape_html(str(a)) for a in rec["addresses"] if a]
        if safe_addresses:
            lines.append(f"   ├─ 🏠 Адреса: {'; '.join(safe_addresses)}")
    
    # Заметки
    if rec.get("notes"):
        safe_notes = [escape_html(str(n)) for n in rec["notes"] if n]
        if safe_notes:
            lines.append(f"   ├─ 📝 Заметки: {' | '.join(safe_notes)}")
    
    # Источники
    if rec.get("sources"):
        safe_sources = [escape_html(str(s)) for s in rec["sources"] if s]
        if safe_sources:
            lines.append(f"   ├─ 📂 Источники: {'; '.join(safe_sources)}")
    
    # Подтверждения
    if rec.get("confirmations"):
        safe_conf = [escape_html(str(c)) for c in rec["confirmations"] if c]
        if safe_conf:
            lines.append(f"   └─ ✅ Подтверждения: {' | '.join(safe_conf)}")
    
    # Если нет данных
    if len(lines) == 1:  # только номер
        lines.append("   └─ ❌ Данные не найдены")

    return "\n".join(lines)
