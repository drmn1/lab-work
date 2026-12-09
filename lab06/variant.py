numbers = []
for part in input("Целые числа через пробел: ").split():
    numbers.append(int(part))

selected = []
for number in numbers:
    if number != 0:
        selected.append(number)

count = len(selected)
total = sum(selected)
ordered = sorted(selected)
print(f"Значения: {selected}")
print(f"Количество: {count}")
print(f"Сумма: {total}")
print(f"Отсортированная копия: {ordered}")
