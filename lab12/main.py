"""Консольное приложение «План задач по программированию» (вариант 9)."""

from __future__ import annotations

from pathlib import Path

from logic import add_record, delete_record, find_records, set_completed, statistics
from storage import DataFileError, load_records, save_records


DATA_FILE = Path(__file__).resolve().with_name("data.json")


def format_points(value: int) -> str:
    """Возвращает корректную русскую форму слова «балл»."""
    last_two = value % 100
    last_one = value % 10
    if 11 <= last_two <= 14:
        word = "баллов"
    elif last_one == 1:
        word = "балл"
    elif 2 <= last_one <= 4:
        word = "балла"
    else:
        word = "баллов"
    return f"{value} {word}"


def print_menu() -> None:
    print("========== ПЛАН ЗАДАЧ ПО ПРОГРАММИРОВАНИЮ ==========")
    print("1. Показать задачи")
    print("2. Добавить задачу")
    print("3. Найти задачу")
    print("4. Изменить статус задачи")
    print("5. Удалить задачу")
    print("6. Показать статистику")
    print("7. Сохранить данные")
    print("8. Выйти")


def read_nonempty(prompt: str, error_message: str) -> str:
    """Повторяет ввод, пока пользователь не введёт непустую строку."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(error_message)


def read_positive_id() -> int:
    """Запрашивает положительный целочисленный ID."""
    while True:
        raw_value = input("Введите ID задачи: ").strip()
        try:
            record_id = int(raw_value)
        except ValueError:
            print("Ошибка: ID должен быть целым положительным числом.")
            continue
        if record_id <= 0:
            print("Ошибка: ID должен быть больше нуля.")
            continue
        return record_id


def read_amount() -> int:
    """Запрашивает целое количество баллов не меньше нуля."""
    while True:
        raw_value = input("Количество баллов: ").strip()
        try:
            amount = int(raw_value)
        except ValueError:
            print("Ошибка: введите целое число.")
            continue
        if amount < 0:
            print("Ошибка: количество баллов не может быть отрицательным.")
            continue
        return amount


def show_records(records: list[dict]) -> None:
    """Печатает записи в порядке возрастания ID."""
    print("\n--- Список задач ---")
    if not records:
        print("Нет записей")
        return

    for record in sorted(records, key=lambda item: item["id"]):
        status = "Решена" if record["completed"] else "Не решена"
        print(
            f"ID: {record['id']} | {record['title']} | "
            f"Категория: {record['category']} | "
            f"Баллы: {format_points(record['amount'])} | Статус: {status}"
        )


def add_record_interactive(records: list[dict]) -> None:
    title = read_nonempty("Название задачи: ", "Название не должно быть пустым.")
    category = read_nonempty("Категория: ", "Категория не должна быть пустой.")
    amount = read_amount()
    record = add_record(records, title, category, amount)
    print(f"Задача добавлена. Её ID: {record['id']}.")


def find_records_interactive(records: list[dict]) -> None:
    query = input("Введите часть названия для поиска: ").strip()
    if not query:
        print("Поисковый запрос не должен быть пустым.")
        return

    found = find_records(records, query)
    if not found:
        print("По вашему запросу ничего не найдено.")
        return
    print(f"Найдено записей: {len(found)}")
    show_records(found)


def set_status_interactive(records: list[dict]) -> None:
    record_id = read_positive_id()
    record = next((item for item in records if item["id"] == record_id), None)
    if record is None:
        print(f"Задача с ID {record_id} не найдена. Данные не изменены.")
        return

    while True:
        print("1. Решена")
        print("2. Не решена")
        choice = input("Выберите новый статус (1 или 2): ").strip()
        if choice == "1":
            new_status = True
            break
        if choice == "2":
            new_status = False
            break
        print("Ошибка: выберите 1 или 2.")

    set_completed(records, record_id, new_status)
    print("Статус задачи обновлён.")


def delete_record_interactive(records: list[dict]) -> None:
    record_id = read_positive_id()
    if not any(item["id"] == record_id for item in records):
        print(f"Задача с ID {record_id} не найдена. Список не изменён.")
        return

    confirmation = input(f"Удалить задачу с ID {record_id}? Введите «да» для подтверждения: ").strip().casefold()
    if confirmation != "да":
        print("Удаление отменено.")
        return

    delete_record(records, record_id)
    print("Задача удалена.")


def show_statistics(records: list[dict]) -> None:
    stats = statistics(records)
    print("\n--- Статистика ---")
    print(f"Всего задач: {stats['total']}")
    print(f"Решено: {stats['completed']}")
    print(f"Не решено: {stats['not_completed']}")
    print(f"Сумма баллов: {format_points(stats['amount_total'])}")
    print("Баллы по категориям:")
    if not stats["amount_by_category"]:
        print("  Нет данных")
    else:
        for category, amount in stats["amount_by_category"].items():
            print(f"  {category}: {format_points(amount)}")


def save_with_message(records: list[dict]) -> bool:
    """Сохраняет данные; возвращает False и сообщает об ошибке при сбое."""
    try:
        save_records(DATA_FILE, records)
    except (OSError, ValueError, TypeError) as exc:
        print(f"Не удалось сохранить данные: {exc}")
        return False
    print(f"Данные успешно сохранены в файл {DATA_FILE.name}.")
    return True


def ask_exit(records: list[dict]) -> bool:
    """Обрабатывает выход. Возвращает True только при разрешённом выходе."""
    while True:
        answer = input("Сохранить текущие данные перед выходом? (да/нет): ").strip().casefold()
        if answer == "да":
            return save_with_message(records)
        if answer == "нет":
            print("Выход без сохранения.")
            return True
        print("Введите «да» или «нет».")


def main() -> int:
    file_existed = DATA_FILE.exists()
    try:
        records = load_records(DATA_FILE)
    except DataFileError as exc:
        print(f"Ошибка загрузки файла {DATA_FILE.name}: {exc}")
        print("Запуск прекращён. Исходный файл не изменён.")
        return 1

    if file_existed:
        print(f"Загружено записей: {len(records)}.")
    else:
        print("Файл data.json не найден. Начинаем с пустого списка.")
    command = "\n"
    while True:
        print("\033[H\033[J", end="")
        print_menu()

        if command == "1":
            show_records(records)
        elif command == "2":
            add_record_interactive(records)
        elif command == "3":
            find_records_interactive(records)
        elif command == "4":
            set_status_interactive(records)
        elif command == "5":
            delete_record_interactive(records)
        elif command == "6":
            show_statistics(records)
        elif command == "7":
            save_with_message(records)
        elif command == "8":
            if ask_exit(records):
                return 0
        elif command == "\n": None
        else:
            print("\nНеизвестная команда.")

        command = input("\nВыберите пункт меню (1–8): ").strip()

if __name__ == "__main__":
    raise SystemExit(main())
