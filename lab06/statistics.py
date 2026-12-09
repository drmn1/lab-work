parts = input("Целые числа через пробел: ").split()

if len(parts) == 0:
    print("Нет данных")
else:
    numbers = []
    for part in parts:
        numbers.append(int(part))

    count = len(numbers)
    total = sum(numbers)
    minimum = min(numbers)
    maximum = max(numbers)
    average = total / count

    print(f"Количество: {count}")
    print(f"Сумма: {total}")
    print(f"Минимум: {minimum}")
    print(f"Максимум: {maximum}")
    print(f"Среднее: {average:.2f}")
