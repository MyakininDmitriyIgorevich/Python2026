"""Загрузка и сохранение данных проекта в JSON."""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any

from logic import validate_records


class DataFileError(Exception):
    """Ошибка чтения или проверки файла данных."""


def load_records(path: str | Path) -> list[dict[str, Any]]:
    """Загружает и полностью проверяет JSON-файл.

    Если файла нет, возвращает пустой список. Повреждённый JSON, неверная
    кодировка, ошибка чтения или неправильная структура приводят к DataFileError.
    Функция никогда не исправляет и не перезаписывает входной файл.
    """
    file_path = Path(path)
    try:
        raw_text = file_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    except UnicodeDecodeError as exc:
        raise DataFileError(f"файл не является корректным текстом UTF-8: {exc}") from exc
    except OSError as exc:
        raise DataFileError(f"не удалось прочитать файл: {exc}") from exc

    try:
        records = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise DataFileError(
            f"ошибка JSON в строке {exc.lineno}, столбце {exc.colno}: {exc.msg}"
        ) from exc

    try:
        validate_records(records)
    except ValueError as exc:
        raise DataFileError(f"неверная структура данных: {exc}") from exc

    return records


def save_records(path: str | Path, records: list[dict[str, Any]]) -> None:
    """Проверяет и сохраняет записи в UTF-8 JSON.

    Запись выполняется через временный файл с последующей атомарной заменой,
    чтобы сбой во время сохранения не оставил основной файл частично записанным.
    При ошибке возбуждается исключение; сообщение об успехе должен выводить
    вызывающий код только после нормального возврата этой функции.
    """
    validate_records(records)
    file_path = Path(path)
    temporary_path: str | None = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="\n",
            dir=file_path.parent,
            prefix=f".{file_path.name}.",
            suffix=".tmp",
            delete=False,
        ) as temporary_file:
            temporary_path = temporary_file.name
            json.dump(records, temporary_file, ensure_ascii=False, indent=4)
            temporary_file.write("\n")
            temporary_file.flush()
            os.fsync(temporary_file.fileno())

        os.replace(temporary_path, file_path)
        temporary_path = None
    finally:
        if temporary_path is not None:
            try:
                os.unlink(temporary_path)
            except FileNotFoundError:
                pass
