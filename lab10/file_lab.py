def read_matrix(path):
    """Прочитать матрицу из файла.

    Формат:
      первая строка: rows columns (два положительных целых),
      далее ровно rows строк по ровно columns целых чисел.
    Пустые строки и лишние данные — ошибка.
    Один обычный перевод строки после последней строки данных допустим.

    При ошибке формата выбрасывает ValueError с номером строки.
    FileNotFoundError, OSError, UnicodeError пробрасываются наружу.
    """
    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    lines = [line.rstrip("\n").rstrip("\r") for line in lines]

    if len(lines) > 0 and lines[-1] == "":
        lines.pop()

    if len(lines) == 0:
        raise ValueError("Файл пуст")


    header_parts = lines[0].split()
    if len(header_parts) != 2:
        raise ValueError(
            f"Строка 1: ожидалось 2 числа (rows columns), получено {len(header_parts)}"
        )
    try:
        rows = int(header_parts[0])
        columns = int(header_parts[1])
    except ValueError:
        raise ValueError("Строка 1: rows и columns должны быть целыми числами")

    if rows <= 0 or columns <= 0:
        raise ValueError("Строка 1: rows и columns должны быть положительными")

    data_lines = lines[1:]

    if len(data_lines) < rows:
        raise ValueError(
            f"Ожидалось {rows} строк данных, получено {len(data_lines)}"
        )
    if len(data_lines) > rows:
        first_extra = 2 + rows
        raise ValueError(f"Строка {first_extra}: лишние данные")

    matrix = []
    for index, line in enumerate(data_lines, start=2):
        if line.strip() == "":
            raise ValueError(f"Строка {index}: пустая строка недопустима")
        parts = line.split()
        if len(parts) != columns:
            raise ValueError(
                f"Строка {index}: ожидалось {columns} чисел, получено {len(parts)}"
            )
        row = []
        for part in parts:
            try:
                row.append(int(part))
            except ValueError:
                raise ValueError(f"Строка {index}: «{part}» — не целое число")
        matrix.append(row)

    return matrix


def selected_sum(matrix):
    """Вариант 9: сумма элементов последней строки.

    Для [] → 0. В матрице 1×1 последняя строка совпадает с первой,
    но элементы суммируются один раз.
    """
    if len(matrix) == 0:
        return 0
    return sum(matrix[-1])
