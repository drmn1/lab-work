def validate_records(records):
    """Проверить весь набор записей.

    Корень — список; запись — словарь с полями:
      id:        положительное целое (type is int), уникальное;
      title:     непустая строка после strip();
      category:  непустая строка после strip();
      amount:    целое >= 0 (type is int, bool не принимается);
      completed: строго bool.
    Дополнительные ключи допускаются.
    При нарушении — ValueError.
    """
    if not isinstance(records, list):
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise ValueError(f"Запись {index}: ожидался словарь")

        for key in ("id", "title", "category", "amount", "completed"):
            if key not in record:
                raise ValueError(f"Запись {index}: отсутствует поле «{key}»")

        if type(record["id"]) is not int or record["id"] <= 0:
            raise ValueError(f"Запись {index}: id должен быть положительным целым")
        if record["id"] in seen_ids:
            raise ValueError(f"Запись {index}: повтор id={record['id']}")
        seen_ids.add(record["id"])

        if not isinstance(record["title"], str) or record["title"].strip() == "":
            raise ValueError(f"Запись {index}: title должен быть непустой строкой")
        if not isinstance(record["category"], str) or record["category"].strip() == "":
            raise ValueError(f"Запись {index}: category должен быть непустой строкой")

        if type(record["amount"]) is not int or record["amount"] < 0:
            raise ValueError(f"Запись {index}: amount должен быть целым >= 0")
        if type(record["completed"]) is not bool:
            raise ValueError(f"Запись {index}: completed должен быть bool")


def next_id(records):
    """max(id) + 1; для пустого списка — 1."""
    if len(records) == 0:
        return 1
    return max(record["id"] for record in records) + 1


def add_record(records, title, category, amount):
    """Добавить запись; вернуть новую запись.

    title/category обрезаются по краям; amount — целое >= 0.
    Начальный статус False. Список изменяется.
    """
    title = title.strip()
    category = category.strip()
    if title == "":
        raise ValueError("Название не должно быть пустым")
    if category == "":
        raise ValueError("Категория не должна быть пустой")
    if type(amount) is not int or amount < 0:
        raise ValueError("Количество баллов должно быть целым >= 0")

    record = {
        "id": next_id(records),
        "title": title,
        "category": category,
        "amount": amount,
        "completed": False,
    }
    records.append(record)
    return record


def find_records(records, query):
    """Записи, в названии которых есть query без учёта регистра.

    Пустой запрос — ValueError. Исходный список не меняется.
    """
    query = query.strip().lower()
    if query == "":
        raise ValueError("Поисковый запрос не должен быть пустым")

    result = []
    for record in records:
        if query in record["title"].lower():
            result.append(record)
    return result


def set_completed(records, record_id, completed):
    """Установить статус по ID. True при успехе, False если ID не найден."""
    if type(completed) is not bool:
        raise ValueError("completed должен быть bool")
    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True
    return False


def delete_record(records, record_id):
    """Удалить по ID. True при успехе, False если ID не найден."""
    for index, record in enumerate(records):
        if record["id"] == record_id:
            records.pop(index)
            return True
    return False


def statistics(records):
    """Словарь со статистикой; исходные данные не меняются.

    total, completed, not_completed, total_amount, by_category.
    by_category — {category: сумма amount}, категории отсортированы
    по алфавиту при выводе (здесь — обычный dict).
    """
    total = len(records)
    completed = 0
    total_amount = 0
    by_category = {}

    for record in records:
        if record["completed"]:
            completed += 1
        total_amount += record["amount"]
        category = record["category"]
        by_category[category] = by_category.get(category, 0) + record["amount"]

    return {
        "total": total,
        "completed": completed,
        "not_completed": total - completed,
        "total_amount": total_amount,
        "by_category": by_category,
    }
