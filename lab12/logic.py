"""Бизнес-логика проекта «План задач по программированию»."""

from __future__ import annotations

from typing import Any


REQUIRED_FIELDS = ("id", "title", "category", "amount", "completed")


def validate_records(records: Any) -> None:
    """Проверяет весь список записей.

    Вызывает ValueError, если корень не является списком, запись не является
    словарём, отсутствует обязательное поле или поле имеет неверный тип/значение.
    Дополнительные поля разрешены и не удаляются.
    """
    if not isinstance(records, list):
        raise ValueError("корень JSON должен быть списком")

    seen_ids: set[int] = set()
    for index, record in enumerate(records):
        prefix = f"запись №{index + 1}"
        if not isinstance(record, dict):
            raise ValueError(f"{prefix}: ожидался объект (словарь)")

        missing = [field for field in REQUIRED_FIELDS if field not in record]
        if missing:
            raise ValueError(f"{prefix}: отсутствуют обязательные поля: {', '.join(missing)}")

        record_id = record["id"]
        if isinstance(record_id, bool) or not isinstance(record_id, int) or record_id <= 0:
            raise ValueError(f"{prefix}: поле 'id' должно быть положительным целым числом")
        if record_id in seen_ids:
            raise ValueError(f"{prefix}: обнаружен повторяющийся ID {record_id}")
        seen_ids.add(record_id)

        for field in ("title", "category"):
            value = record[field]
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{prefix}: поле '{field}' должно быть непустой строкой")

        amount = record["amount"]
        if isinstance(amount, bool) or not isinstance(amount, int) or amount < 0:
            raise ValueError(f"{prefix}: поле 'amount' должно быть целым числом не меньше нуля")

        if not isinstance(record["completed"], bool):
            raise ValueError(f"{prefix}: поле 'completed' должно иметь логический тип bool")


def add_record(records: list[dict[str, Any]], title: str, category: str, amount: int) -> dict[str, Any]:
    """Добавляет запись, изменяя исходный список, и возвращает её.

    Название и категорию очищает от пробелов по краям. ID равен максимальному
    существующему ID плюс один (или 1 для пустого списка). Новая запись
    изначально не решена. При некорректных аргументах вызывает ValueError.
    """
    validate_records(records)
    if not isinstance(title, str) or not title.strip():
        raise ValueError("название задачи не должно быть пустым")
    if not isinstance(category, str) or not category.strip():
        raise ValueError("категория не должна быть пустой")
    if isinstance(amount, bool) or not isinstance(amount, int) or amount < 0:
        raise ValueError("количество баллов должно быть целым числом не меньше нуля")

    new_record = {
        "id": max((record["id"] for record in records), default=0) + 1,
        "title": title.strip(),
        "category": category.strip(),
        "amount": amount,
        "completed": False,
    }
    records.append(new_record)
    return new_record


def find_records(records: list[dict[str, Any]], query: str) -> list[dict[str, Any]]:
    """Возвращает найденные записи по подстроке названия без учёта регистра.

    Исходный список не изменяется. Пустой запрос вызывает ValueError.
    """
    if not isinstance(query, str) or not query.strip():
        raise ValueError("поисковый запрос не должен быть пустым")
    normalized_query = query.strip().casefold()
    return [record for record in records if normalized_query in record["title"].casefold()]


def set_completed(records: list[dict[str, Any]], record_id: int, completed: bool) -> bool:
    """Явно устанавливает статус записи; возвращает False при неизвестном ID.

    При успехе изменяет запись и возвращает True. Статус должен быть bool,
    ID — положительным целым числом (bool вместо числа не допускается).
    """
    if isinstance(record_id, bool) or not isinstance(record_id, int) or record_id <= 0:
        raise ValueError("ID должен быть положительным целым числом")
    if not isinstance(completed, bool):
        raise ValueError("статус должен иметь логический тип bool")

    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True
    return False


def delete_record(records: list[dict[str, Any]], record_id: int) -> bool:
    """Удаляет запись по ID; возвращает True при успехе и False, если ID не найден."""
    if isinstance(record_id, bool) or not isinstance(record_id, int) or record_id <= 0:
        raise ValueError("ID должен быть положительным целым числом")

    for index, record in enumerate(records):
        if record["id"] == record_id:
            del records[index]
            return True
    return False


def statistics(records: list[dict[str, Any]]) -> dict[str, Any]:
    """Возвращает сводную статистику, не изменяя исходные записи.

    Категории группируются после удаления пробелов по краям и сортируются
    по алфавиту. Возвращаемый словарь содержит total, completed,
    not_completed, amount_total и amount_by_category.
    """
    amount_by_category: dict[str, int] = {}
    completed_count = 0
    amount_total = 0

    for record in records:
        if record["completed"]:
            completed_count += 1
        amount = record["amount"]
        amount_total += amount
        category = record["category"].strip()
        amount_by_category[category] = amount_by_category.get(category, 0) + amount

    sorted_categories = {
        category: amount_by_category[category]
        for category in sorted(amount_by_category)
    }

    total = len(records)
    return {
        "total": total,
        "completed": completed_count,
        "not_completed": total - completed_count,
        "amount_total": amount_total,
        "amount_by_category": sorted_categories,
    }
