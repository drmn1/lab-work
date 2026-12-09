def sum_digits(number):
    """Вернуть сумму цифр модуля целого числа. Для 0 → 0."""
    number = abs(number)
    total = 0
    while number > 0:
        total += number % 10
        number //= 10
    return total


def average(numbers):
    """Вернуть среднее списка или None для пустого списка.

    Исходный список не изменяется.
    """
    if len(numbers) == 0:
        return None
    return sum(numbers) / len(numbers)


def normalize_text(text):
    """Нижний регистр, без пробелов по краям, один пробел между словами."""
    return " ".join(text.lower().split())


def select_numbers(numbers, threshold):
    """Вариант 9: вернуть числа от 0 до threshold включительно.

    Порядок и повторы сохраняются. threshold — целое неотрицательное.
    Возвращается новый список; исходный не меняется.
    """
    result = []
    for number in numbers:
        if 0 <= number <= threshold:
            result.append(number)
    return result


def is_palindrome(text):
    """Дополнительно: палиндром по правилам работы №5.

    Игнорируются регистр и обычные пробелы; пунктуация сравнивается.
    Для пустого нормализованного текста → False.
    """
    clean = text.lower().replace(" ", "")
    if clean == "":
        return False
    return clean == clean[::-1]
