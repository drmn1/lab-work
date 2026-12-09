from pathlib import Path

from files_lab import read_matrix, selected_sum
from table import column_sums, row_sums


def read_positive_integer(prompt):
    """Повторять ввод, пока не получено целое > 0.

    Различаем «не целое число» и «должно быть больше нуля».
    """
    while True:
        text = input(prompt)
        try:
            value = int(text)
        except ValueError:
            print("Не целое число. Повторите ввод.")
            continue
        if value <= 0:
            print("Должно быть больше нуля.")
            continue
        return value


def main():
    folder = Path(__file__).resolve().parent
    source = folder / "matrix.txt"
    report = folder / "report.txt"
    try:
        matrix = read_matrix(source)
    except FileNotFoundError:
        print(f"Файл не найден: {source}")
        return
    except UnicodeError:
        print("Ошибка кодировки входного файла (ожидается UTF-8)")
        return
    except OSError as error:
        print(f"Ошибка доступа к файлу: {error}")
        return
    except ValueError as error:
        print(f"Ошибка формата: {error}")
        return

    rs = row_sums(matrix)
    cs = column_sums(matrix)
    variant_result = selected_sum(matrix)

    lines = [
        "Суммы строк: " + " ".join(str(value) for value in rs),
        "Суммы столбцов: " + " ".join(str(value) for value in cs),
        f"Результат варианта: {variant_result}",
    ]

    try:
        with open(report, "w", encoding="utf-8") as file:
            file.write("\n".join(lines) + "\n")
    except OSError as error:
        print(f"Не удалось записать отчёт: {error}")
        return

    print(f"Отчёт записан: {report}")


if __name__ == "__main__":
    main()
