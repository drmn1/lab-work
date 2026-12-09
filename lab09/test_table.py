from table import column_sums, diagonal_pattern, row_sums, transform

# Суммы строк и столбцов
m1 = [[1, 2, 3], [4, 5, 6]]
assert row_sums(m1) == [6, 15]
assert column_sums(m1) == [5, 7, 9]

# Одна ячейка
assert row_sums([[7]]) == [7]
assert column_sums([[7]]) == [7]

# Один столбец
assert row_sums([[1], [-1], [0]]) == [1, -1, 0]
assert column_sums([[1], [-1], [0]]) == [0]

# Пустая матрица
assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []

# Диагональный узор
assert diagonal_pattern(1) == [[0]]
assert diagonal_pattern(3) == [
    [0, 1, 1],
    [2, 0, 1],
    [2, 2, 0],
]

control = [[-2, 0, 3], [4, -5, 6]]
assert transform(control) == [[-2, 3, 3], [4, -5, 3]]
assert transform([[0]]) == [[3]]
assert transform([[-9]]) == [[3]]
assert transform([[9]]) == [[3]]
assert transform([[1, 2, 4, 5]]) == [[1, 2, 4, 5]]
assert transform([[-6, -3]]) == [[3, 3]]

before = [[-2, 0, 3], [4, -5, 6]]
snapshot = [row.copy() for row in before]

result = transform(before)
result[0][0] = 999
assert before == snapshot
assert result[0] is not result[1]

matrix = [[3, 3], [3, 3]]
new_matrix = transform(matrix)
new_matrix[0][0] = 100
assert matrix == [[3, 3], [3, 3]]

print("Все проверки пройдены")
