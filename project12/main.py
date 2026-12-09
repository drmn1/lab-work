import json
from pathlib import Path

from logic import (
    add_record,
    delete_record,
    find_records,
    set_completed,
    statistics,
    validate_records,
)
from storage import load_records, save_records

UNIT = "баллов"


def read_non_empty(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Значение не должно быть пустым.")


def read_non_negative_int(prompt):
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("Введите целое число.")
            continue
        if value < 0:
            print("Число должно быть не меньше 0.")
            continue
        return value


def read_positive_int(prompt):
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("Введите целое число.")
            continue
        if value <= 0:
            print("ID должен быть положительным.")
            continue
        return value


def print_records(records):
    if len(records) == 0:
        print("Нет записей")
        return
    for record in sorted(records, key=lambda item: item["id"]):
        status = "решена" if record["completed"] else "не решена"
        print(
            f"{record['id']}. {record['title']} | "
            f"{record['category']} | {record['amount']} {UNIT} | {status}"
        )


def do_save(path, records):
    """Вернуть True при успешной записи, False при ошибке."""
    try:
        save_records(path, records)
        print("Данные сохранены.")
        return True
    except OSError as error:
        print(f"Ошибка сохранения: {error}")
        return False


def main():
    folder = Path(__file__).resolve().parent
    path = folder / "data.json"

    try:
        records = load_records(path)
    except FileNotFoundError:
        records = []
        print("Файл data.json не найден — начинаем с пустого списка.")
    except UnicodeError:
        print("Ошибка кодировки data.json (ожидается UTF-8). Запуск остановлен.")
        return
    except json.JSONDecodeError as error:
        print(f"Ошибка JSON: {error}. Запуск остановлен.")
        return
    except OSError as error:
        print(f"Ошибка доступа к data.json: {error}. Запуск остановлен.")
        return

    try:
        validate_records(records)
    except ValueError as error:
        print(f"Ошибка структуры data.json: {error}. Запуск остановлен.")
        return

    while True:
        print("\n1 — показать записи")
        print("2 — добавить запись")
        print("3 — найти записи")
        print("4 — изменить статус")
        print("5 — удалить запись")
        print("6 — статистика")
        print("7 — сохранить")
        print("0 — выход")

        choice = input("Команда: ").strip()

        if choice == "1":
            print_records(records)
        elif choice == "2":
            title = read_non_empty("Название: ")
            category = read_non_empty("Категория: ")
            amount = read_non_negative_int("Количество баллов: ")
            record = add_record(records, title, category, amount)
            print(f"Добавлена запись ID {record['id']}.")
        elif choice == "3":
            query = input("Подстрока названия: ")
            try:
                found = find_records(records, query)
            except ValueError as error:
                print(f"Ошибка поиска: {error}")
                continue
            if len(found) == 0:
                print("Ничего не найдено.")
            else:
                print_records(found)
        elif choice == "4":
            record_id = read_positive_int("ID записи: ")
            answer = input("Отметить как решённую? (да/нет): ").strip().lower()
            if answer == "да":
                completed = True
            elif answer == "нет":
                completed = False
            else:
                print("Ожидалось «да» или «нет».")
                continue
            if set_completed(records, record_id, completed):
                print("Статус изменён.")
            else:
                print("Запись с таким ID не найдена.")
        elif choice == "5":
            record_id = read_positive_int("ID записи: ")
            answer = input("Подтвердить удаление? (да/нет): ").strip().lower()
            if answer != "да":
                print("Удаление отменено.")
                continue
            if delete_record(records, record_id):
                print("Запись удалена.")
            else:
                print("Запись с таким ID не найдена.")
        elif choice == "6":
            stats = statistics(records)
            print(f"Всего записей: {stats['total']}")
            print(f"Решено: {stats['completed']}")
            print(f"Не решено: {stats['not_completed']}")
            print(f"Сумма баллов: {stats['total_amount']}")
            print("По категориям:")
            if len(stats["by_category"]) == 0:
                print("  (пусто)")
            else:
                for category in sorted(stats["by_category"]):
                    print(f"  {category}: {stats['by_category'][category]}")
        elif choice == "7":
            do_save(path, records)
        elif choice == "0":
            while True:
                answer = input("Сохранить данные перед выходом? (да/нет): ").strip().lower()
                if answer == "да":
                    if do_save(path, records):
                        return
                    break
                elif answer == "нет":
                    return
                else:
                    print("Ожидалось «да» или «нет».")
        else:
            print("Неизвестная команда.")


if __name__ == "__main__":
    main()
