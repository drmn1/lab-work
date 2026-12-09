import json
from pathlib import Path

from analysis import (
    completion_counts,
    leader_task_ids,
    select_tasks,
    top_users,
    validate_todos,
)


def read_positive_int(prompt):
    """Положительное целое с повторным вводом при ошибке."""
    while True:
        text = input(prompt)
        try:
            value = int(text)
        except ValueError:
            print("Не целое число. Повторите ввод.")
            continue
        if value <= 0:
            print("Должно быть больше нуля.")
            continue
        return value


def main():
    folder = Path(__file__).resolve().parent
    source = folder / "todos.json"

    try:
        with open(source, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"Файл не найден: {source}")
        return
    except UnicodeError:
        print("Ошибка кодировки входного файла")
        return
    except json.JSONDecodeError as error:
        print(f"Ошибка JSON: {error}")
        return
    except OSError as error:
        print(f"Ошибка доступа: {error}")
        return

    try:
        validate_todos(data)
    except ValueError as error:
        print(f"Ошибка структуры: {error}")
        return

    counts = completion_counts(data)
    leaders = top_users(counts)
    task_ids = leader_task_ids(data, leaders)

    print(f"Количества завершённых: {counts}")
    print(f"Лидеры: {leaders}")
    print(f"Задачи лидеров: {task_ids}")

    leaders_path = folder / "leaders.json"
    try:
        with open(leaders_path, "w", encoding="utf-8") as file:
            json.dump(task_ids, file, ensure_ascii=False, indent=2)
    except OSError as error:
        print(f"Не удалось сохранить leaders.json: {error}")
        return

    user_id = read_positive_int("user_id: ")
    parameter = input("Подстрока для начала названия: ")
    try:
        selected = select_tasks(data, user_id, parameter)
    except ValueError as error:
        print(f"Ошибка параметра: {error}")
        return

    selected_path = folder / "selected.json"
    try:
        with open(selected_path, "w", encoding="utf-8") as file:
            json.dump(selected, file, ensure_ascii=False, indent=2)
    except OSError as error:
        print(f"Не удалось сохранить selected.json: {error}")
        return

    print(f"Выбрано задач: {len(selected)}")
    for record in selected:
        print(f"  id={record['id']}, title={record['title']}")


if __name__ == "__main__":
    main()
