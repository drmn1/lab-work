from pathlib import Path
from tempfile import TemporaryDirectory

from files_lab import read_matrix, selected_sum


def expect_value_error(text):
    """Записать text в temp-файл и ожидать ValueError."""
    with TemporaryDirectory() as directory:
        path = Path(directory) / "matrix.txt"
        path.write_text(text, encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError:
            return True
        else:
            assert False, "Ошибка не обнаружена"


with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("1 2\n7 -1\n", encoding="utf-8")
    assert read_matrix(path) == [[7, -1]]

with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("1 1\n0\n", encoding="utf-8")
    assert read_matrix(path) == [[0]]

with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("2 3\n1 -2 3\n4 0 -6\n", encoding="utf-8")
    assert read_matrix(path) == [[1, -2, 3], [4, 0, -6]]

assert expect_value_error("")
assert expect_value_error("0 3\n")
assert expect_value_error("1 2\n1\n")
assert expect_value_error("1 2\n1 x\n")
assert expect_value_error("1 1\n7\n8\n")
assert expect_value_error("1 2\n\n7 8\n")
assert expect_value_error("abc\n")
assert expect_value_error("1 2 3\n")

with TemporaryDirectory() as directory:
    missing = Path(directory) / "no_such_file.txt"
    try:
        read_matrix(missing)
    except FileNotFoundError:
        pass
    else:
        assert False, "Ожидалось FileNotFoundError"

assert selected_sum([[1, -2, 3], [4, 0, -6]]) == -2
assert selected_sum([[7, -1]]) == 6
assert selected_sum([[5]]) == 5
assert selected_sum([[-2, 0, 3], [4, -5, 6]]) == 5
assert selected_sum([]) == 0

print("Все проверки пройдены")
