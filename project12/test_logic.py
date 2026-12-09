from logic import (
    add_record,
    delete_record,
    find_records,
    next_id,
    set_completed,
    statistics,
    validate_records,
)

valid = [
    {"id": 1, "title": "A", "category": "x", "amount": 4, "completed": False},
]
validate_records(valid)

def expect_value_error(records):
    try:
        validate_records(records)
    except ValueError:
        return True
    else:
        assert False, "Ошибка не обнаружена"

assert expect_value_error({"id": 1})
assert expect_value_error([{"id": 1, "title": "A", "category": "x",
                            "amount": 1}])
assert expect_value_error([{"id": True, "title": "A", "category": "x",
                            "amount": 1, "completed": False}])
assert expect_value_error([{"id": 1, "title": "  ", "category": "x",
                            "amount": 1, "completed": False}])
assert expect_value_error([{"id": 1, "title": "A", "category": "x",
                            "amount": -1, "completed": False}])
assert expect_value_error([{"id": 1, "title": "A", "category": "x",
                            "amount": 1.5, "completed": False}])
assert expect_value_error([{"id": 1, "title": "A", "category": "x",
                            "amount": 1, "completed": "false"}])
assert expect_value_error([{"id": 1, "title": "A", "category": "x",
                            "amount": 1, "completed": False},
                           {"id": 1, "title": "B", "category": "y",
                            "amount": 2, "completed": True}])

assert next_id([]) == 1
assert next_id([{"id": 5}, {"id": 2}]) == 6

records = []
record = add_record(records, "  Python  ", "  учёба  ", 4)
assert record["id"] == 1
assert record["title"] == "Python"
assert record["category"] == "учёба"
assert record["amount"] == 4
assert record["completed"] is False

add_record(records, "Циклы", "учёба", 2)
assert len(records) == 2
assert records[1]["id"] == 2

add_record(records, "Python", "учёба", 1)
assert len(records) == 3
assert records[2]["id"] == 3
for bad in [("", "x", 1), ("A", "", 1), ("A", "x", -1)]:
    try:
        add_record(records, *bad)
    except ValueError:
        pass
    else:
        assert False, "Ожидалось ValueError"
assert len(records) == 3


assert [r["id"] for r in find_records(records, "PY")] == [1, 3]
assert [r["id"] for r in find_records(records, "цикл")] == [2]
assert find_records(records, "zzz") == []
try:
    find_records(records, "   ")
except ValueError:
    pass
else:
    assert False, "Ожидалось ValueError"

assert set_completed(records, 1, True) is True
assert records[0]["completed"] is True
assert set_completed(records, 999, True) is False
assert len(records) == 3

records2 = [{"id": 1}, {"id": 2}]
assert delete_record(records2, 1) is True
assert records2 == [{"id": 2}]
assert next_id(records2) == 3
assert delete_record(records2, 999) is False

records = [
    {"id": 1, "title": "A", "category": "учёба", "amount": 4, "completed": False},
    {"id": 2, "title": "B", "category": "учёба", "amount": 2, "completed": True},
    {"id": 3, "title": "C", "category": "практика", "amount": 3, "completed": True},
]
snapshot = [dict(r) for r in records]
stats = statistics(records)
assert stats["total"] == 3
assert stats["completed"] == 2
assert stats["not_completed"] == 1
assert stats["total_amount"] == 9
assert stats["by_category"] == {"учёба": 6, "практика": 3}
assert records == snapshot

assert statistics([]) == {
    "total": 0, "completed": 0, "not_completed": 0,
    "total_amount": 0, "by_category": {},
}

print("Логика: все проверки пройдены")
