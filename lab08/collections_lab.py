def word_counts(text):
    """Вернуть словарь «слово → количество».

    Нижний регистр, разбиение по пробельным символам,
    удаление .,!?;: с краёв слова, пустые результаты пропускаются.
    Пустой текст даёт {}.
    """
    counts = {}
    for word in text.lower().split():
        clean = word.strip(".,!?;:")
        if clean == "":
            continue
        counts[clean] = counts.get(clean, 0) + 1
    return counts


def print_counts(counts):
    """Вывести пары по алфавиту."""
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")


def common_topics(first, second):
    """Отсортированный список общих тем (множества)."""
    return sorted(set(first) & set(second))


def all_topics(first, second):
    """Отсортированный список всех уникальных тем (множества)."""
    return sorted(set(first) | set(second))


def demo_record():
    """Демонстрация словаря и кортежа."""
    record = {"title": "Python", "hours": 4}
    record["hours"] = 6
    record["completed"] = False

    pair = (record["title"], record["hours"])
    name, hours = pair
    print(f"Запись: {record}")
    print(f"Пара: {name}, {hours}")


def totals_by_category(records):
    """Словарь сумм amount по категориям.

    Вариант 9: amount — количество баллов.
    Исходные записи не изменяются.
    """
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals


def titles_in_category(records, category):
    """Названия в исходном порядке для указанной категории."""
    titles = []
    for record in records:
        if record["category"] == category:
            titles.append(record["title"])
    return titles


def summary_pairs(records):
    """Список пар (category, total): сначала по убыванию суммы,
    затем по названию категории.
    """
    totals = totals_by_category(records)
    return sorted(totals.items(), key=lambda item: (-item[1], item[0]))


if __name__ == "__main__":
    text = input("Текст: ")
    counts = word_counts(text)
    print_counts(counts)

    first = input("Темы 1 через пробел: ").split()
    second = input("Темы 2 через пробел: ").split()
    print(f"Общие: {common_topics(first, second)}")
    print(f"Все: {all_topics(first, second)}")

    demo_record()

    records = [
        {"title": "A", "category": "основное", "amount": 4},
        {"title": "B", "category": "дополнительное", "amount": 2},
        {"title": "C", "category": "основное", "amount": 3},
        {"title": "D", "category": "основное", "amount": 1},
        {"title": "E", "category": "практика", "amount": 5},
    ]
    totals = totals_by_category(records)
    print("Сводка по категориям:")
    for category in sorted(totals):
        print(f"  {category}: {totals[category]}")

    wanted = input("Категория для поиска: ")
    print(f"Названия: {titles_in_category(records, wanted)}")

    print(f"Сводка с сортировкой: {summary_pairs(records)}")
