import json
from pathlib import Path


def load_records(path):
    """Прочитать JSON. Пробрасывает FileNotFoundError/OSError/
    UnicodeError/JSONDecodeError наружу.
    """
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_records(path, records):
    """Записать JSON в UTF-8. Пробрасывает OSError наружу."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)
