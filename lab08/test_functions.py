from functions import (
    average,
    is_palindrome,
    normalize_text,
    select_numbers,
    sum_digits,
)
assert sum_digits(0) == 0
assert sum_digits(507) == 12
assert sum_digits(-507) == 12
assert average([]) is None
assert average([2, 4, 6]) == 4
assert normalize_text("  ПРИВЕТ   Мир  ") == "привет мир"
assert normalize_text("   ") == ""

assert abs(average([1, 2]) - 1.5) < 1e-9
base = [-5, 0, 2, 5]

assert select_numbers(base, 2) == [0, 2]
assert select_numbers([], 2) == []
assert select_numbers([0, 1, 2], 2) == [0, 1, 2]
assert select_numbers([-1, 0], 0) == [0]
assert select_numbers([1, 2, 3], 0) == []
assert select_numbers([3, 4], 2) == []
assert select_numbers([2, 1, 2, 0], 2) == [2, 1, 2, 0]
assert select_numbers([1, 1, 1], 2) == [1, 1, 1]

before = base.copy()
select_numbers(base, 2)
assert base == before

assert is_palindrome("А роза упала на лапу Азора") is True
assert is_palindrome("Python") is False
assert is_palindrome("   ") is False
assert is_palindrome("А!") is False   

print("Все проверки пройдены")
