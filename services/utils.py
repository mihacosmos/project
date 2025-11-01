import html
from typing import Optional, Union, Iterable

from aiogram import types
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import config

# Максимальная длина сообщения в Telegram (лимит 4096). Делаем запас.
MAX_LEN = 4000

# -------------------------------
# Текстовые утилиты
# -------------------------------
def escape_html(text: str) -> str:
    """
    Экранирует спецсимволы для безопасного HTML.
    Превращает < > & в &lt; &gt; &amp;.
    """
    return html.escape(str(text), quote=False)


def safe_join(items: Iterable, sep: str = "\n") -> str:
    """
    Приводит элементы к строке, экранирует и объединяет.
    Удобно для списков адресов, заметок и т.п.
    """
    return sep.join(escape_html(str(x)) for x in items if x)

# -------------------------------
# Отправка и редактирование сообщений
# -------------------------------
async def send_long_message(
    target: Union[types.Message, types.CallbackQuery],
    text: str,
    reply_markup: Optional[InlineKeyboardMarkup] = None,
):
    """
    Универсальная функция для отправки длинных сообщений.
    target — это либо Message, либо CallbackQuery.
    reply_markup прикрепляется только к последнему куску.
    """
    # Определяем контекст отправки
    if isinstance(target, types.CallbackQuery):
        chat = target.message
        send = chat.answer
    else:
        chat = target
        send = chat.answer

    # Режем текст на куски
    chunks = [text[i:i + MAX_LEN] for i in range(0, len(text), MAX_LEN)]
    if not chunks:
        # пустая строка — отправим хоть что-то, чтобы не падать
        chunks = [""]

    for i, chunk in enumerate(chunks):
        is_last = i == len(chunks) - 1
        try:
            await send(
                chunk,
                reply_markup=reply_markup if is_last else None,
                parse_mode="HTML",
            )
        except TelegramBadRequest as e:
            # Если ошибка форматирования — пробуем отправить без HTML
            if "can't parse entities" in str(e).lower():
                await send(
                    chunk,
                    reply_markup=reply_markup if is_last else None,
                )
            else:
                raise


async def edit_or_send_message(
    message: types.Message,
    text: str,
    last_msg: Optional[types.Message] = None,
) -> types.Message:
    """
    Обновляет прогресс:
    - если есть last_msg, пытается обновить его через edit_text
    - если не получилось (например, текст не изменился), отправляет новое сообщение
    Возвращает объект сообщения, чтобы потом можно было обновлять дальше.
    """
    try:
        if last_msg:
            return await last_msg.edit_text(text, parse_mode="HTML")
        else:
            return await message.answer(text, parse_mode="HTML")
    except TelegramBadRequest as e:
        # Специально ловим "Message is not modified" — просто возвращаем last_msg
        if "message is not modified" in str(e).lower():
            return last_msg or message
        # Проблемы с HTML — отправим без форматирования
        if "can't parse entities" in str(e).lower():
            if last_msg:
                try:
                    return await last_msg.edit_text(text)
                except TelegramBadRequest:
                    return await message.answer(text)
            return await message.answer(text)
        # Любая другая ошибка — отправляем новое сообщение
        return await message.answer(text)
    except Exception:
        return await message.answer(text)

# -------------------------------
# Клавиатуры
# -------------------------------
def kb_export_entry() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📂 Загрузить файл", callback_data="export_upload_file")],
        [InlineKeyboardButton(text="📝 Ввести список номеров", callback_data="export_enter_phones")],
    ])


def kb_format_choice() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="XLSX", callback_data="export_format:xlsx")],
        [InlineKeyboardButton(text="CSV (amo)", callback_data="export_format:csv")],
    ])


def kb_urgent() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🚀 Быстрая выгрузка", callback_data="urgent_export:start")],
    ])


def kb_back() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="↩️ Вернуться", callback_data="back_to_menu")],
    ])

# Импортируем функции логирования из единого сервиса
from services.logging_service import safe_log, normalize_log
