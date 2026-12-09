def validate_todos(data):
    """Проверить структуру набора задач.

    Корень — список; каждая запись — словарь с:
      id:       положительное целое (type is int)
      userId:   положительное целое (type is int)
      title:    непустая строка
      completed: логическое (type is bool)
    id уникален. Дополнительные ключи допустимы.
    При нарушении — ValueError.
    """
    if not isinstance(data, list):
        raise ValueError("Корень должен быть списком")

    seen_ids = set()
    for index, record in enumerate(data):
        if not isinstance(record, dict):
            raise ValueError(f"Запись {index}: ожидался словарь")

        for key in ("id", "userId", "title", "completed"):
            if key not in record:
                raise ValueError(f"Запись {index}: отсутствует поле «{key}»")
        if type(record["id"]) is not int or record["id"] <= 0:
            raise ValueError(f"Запись {index}: id должен быть положительным целым")
        if type(record["userId"]) is not int or record["userId"] <= 0:
            raise ValueError(f"Запись {index}: userId должен быть положительным целым")
        if not isinstance(record["title"], str) or record["title"] == "":
            raise ValueError(f"Запись {index}: title должен быть непустой строкой")
        if type(record["completed"]) is not bool:
            raise ValueError(f"Запись {index}: completed должен быть логическим")

        if record["id"] in seen_ids:
            raise ValueError(f"Запись {index}: повтор id={record['id']}")
        seen_ids.add(record["id"])


def completion_counts(todos):
    """Словарь {userId: количество завершённых задач}.

    Включает всех пользователей набора, даже с нулём завершённых.
    """
    counts = {}
    for record in todos:
        user = record["userId"]
        if user not in counts:
            counts[user] = 0
        if record["completed"]:
            counts[user] += 1
    return counts


def top_users(counts):
    """Отсортированный список userId с максимальным числом завершённых.

    Для пустого словаря или максимума 0 → [].
    """
    if len(counts) == 0:
        return []
    maximum = max(counts.values())
    if maximum == 0:
        return []
    leaders = []
    for user in counts:
        if counts[user] == maximum:
            leaders.append(user)
    return sorted(leaders)


def leader_task_ids(todos, leaders):
    """id завершённых задач лидеров в исходном порядке."""
    result = []
    for record in todos:
        if record["userId"] in leaders and record["completed"]:
            result.append(record["id"])
    return result


def select_tasks(todos, user_id, parameter=None):
    """Вариант 9: задачи пользователя, название которых начинается
    с подстроки parameter (без учёта регистра).

    parameter — непустая строка после strip().
    Неизвестный пользователь → []. Порядок сохраняется.
    """
    if not isinstance(parameter, str) or parameter.strip() == "":
        raise ValueError("Параметр должен быть непустой строкой")
    prefix = parameter.strip().lower()

    result = []
    for record in todos:
        if record["userId"] != user_id:
            continue
        if record["title"].lower().startswith(prefix):
            result.append(record)
    return result
