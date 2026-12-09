import json
from pathlib import Path

from analysis import (
    completion_counts,
    leader_task_ids,
    select_tasks,
    top_users,
    validate_todos,
)

todos = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True},
]
validate_todos(todos)
assert completion_counts(todos) == {5: 2, 10: 2}
assert top_users(completion_counts(todos)) == [5, 10]
assert leader_task_ids(todos, [5, 10]) == [1, 3, 4, 5]
assert completion_counts([]) == {}
assert top_users({}) == []

only_false = [
    {"id": 1, "userId": 5, "title": "A", "completed": False},
]
assert completion_counts(only_false) == {5: 0}
assert top_users({5: 0}) == []
assert top_users({1: 1, 2: 1, 3: 1}) == [1, 2, 3]
assert top_users({7: 3, 8: 1}) == [7]

assert [r["id"] for r in select_tasks(todos, 5, "с")] == [5]
assert [r["id"] for r in select_tasks(todos, 5, "С")] == [5]
assert select_tasks(todos, 999, "с") == []     
assert select_tasks(todos, 5, "яяя") == []  
assert select_tasks(todos, 10, "С") == []
assert [r["id"] for r in select_tasks(todos, 10, "ф")] == [4]

def expect_value_error(data):
    try:
        validate_todos(data)
    except ValueError:
        return True
    else:
        assert False, "Ошибка не обнаружена"

assert expect_value_error({"id": 1})
assert expect_value_error([
    {"id": 1, "userId": 5, "title": "A", "completed": True},
    {"id": 1, "userId": 5, "title": "B", "completed": True},
])
assert expect_value_error([
    {"id": 1, "title": "A", "completed": True},
])
assert expect_value_error([
    {"id": 1, "userId": 5, "title": "A", "completed": "false"},
])
assert expect_value_error([
    {"id": True, "userId": 5, "title": "A", "completed": True},
])

selected = select_tasks(todos, 5, "с")
restored = json.loads(json.dumps(selected, ensure_ascii=False))
assert restored == selected

print("Все проверки пройдены")
