import json
from pathlib import Path
from tempfile import TemporaryDirectory

from logic import validate_records
from storage import load_records, save_records

records = [
    {"id": 1, "title": "A", "category": "x", "amount": 4, "completed": False},
    {"id": 2, "title": "B", "category": "y", "amount": 2, "completed": True},
]

with TemporaryDirectory() as directory:
    path = Path(directory) / "data.json"

    try:
        load_records(path)
    except FileNotFoundError:
        pass
    else:
        assert False, "Ожидалось FileNotFoundError"

    save_records(path, records)
    loaded = load_records(path)
    assert loaded == records
    validate_records(loaded)
    cyr = [{"id": 1, "title": "Проект", "category": "учёба",
            "amount": 5, "completed": True}]
    save_records(path, cyr)
    text = path.read_text(encoding="utf-8")
    assert "Проект" in text
    assert load_records(path) == cyr

    path.write_text("{bad json", encoding="utf-8")
    try:
        load_records(path)
    except json.JSONDecodeError:
        pass
    else:
        assert False, "Ожидалось JSONDecodeError"

print("Хранение: все проверки пройдены")
