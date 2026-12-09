def row_sums(matrix):
    """Список сумм строк. Для [] → []."""
    result = []
    for row in matrix:
        result.append(sum(row))
    return result


def column_sums(matrix):
    """Список сумм столбцов. Для [] → [].

    Непустая матрица прямоугольная и имеет хотя бы один столбец.
    """
    if len(matrix) == 0:
        return []
    columns = len(matrix[0])
    result = []
    for column in range(columns):
        total = 0
        for row in matrix:
            total += row[column]
        result.append(total)
    return result


def diagonal_pattern(size):
    """Квадратная таблица size×size: диагональ 0, выше 1, ниже 2."""
    matrix = []
    for row in range(size):
        new_row = []
        for column in range(size):
            if row == column:
                new_row.append(0)
            elif row < column:
                new_row.append(1)
            else:
                new_row.append(2)
        matrix.append(new_row)
    return matrix


def transform(matrix):
    """Вариант 9: кратные 3 заменить числом 3.

    Возвращает НОВУЮ матрицу той же формы; исходная не меняется.
    Для [] → [].
    """
    result = []
    for row in matrix:
        new_row = []
        for value in row:
            if value % 3 == 0:
                new_row.append(3)
            else:
                new_row.append(value)
        result.append(new_row)
    return result
