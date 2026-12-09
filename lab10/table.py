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
