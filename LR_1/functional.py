"""Лабораторная работа № 1. Функциональный вариант с match/case (Python 3.10+)."""

import math
import sys


def parse_real(text):
    """Чистая функция: число либо None, если значение некорректно."""
    try:
        number = float(text)
    except (ValueError, TypeError):
        return None
    return number if math.isfinite(number) else None


def read_coefficient(name, argument=None):
    """Сопоставляет состояние ввода с образцом; при ошибке запрашивает вновь."""
    value_text = argument
    while True:
        match value_text:
            case None:
                value_text = input(f"Введите {name}: ")
            case _:
                pass
        match parse_real(value_text):
            case None:
                print(f"Некорректное значение {name}: {value_text!r}. Повторите ввод.")
                value_text = None
            case number:
                return number


def x_roots_from_y(y):
    """Чистая функция: кортеж действительных x для заданного y = x²."""
    match y:
        case value if value < 0:
            return ()
        case 0.0:
            return (0.0,)
        case value:
            x = math.sqrt(value)
            return (-x, x)


def solve(a, b, c):
    """Чистая функция: (дискриминант, корни либо маркер 'all')."""
    d = b * b - 4 * a * c
    match (a, b, c):
        case (0.0, 0.0, 0.0):
            return d, "all"
        case (0.0, 0.0, _):
            return d, ()
        case (0.0, _, _):
            return d, x_roots_from_y(-c / b)
        case _:
            pass

    match d:
        case value if value < 0:
            return d, ()
        case 0.0:
            y_values = (-b / (2 * a),)
        case value:
            root_d = math.sqrt(value)
            y_values = ((-b - root_d) / (2 * a),
                        (-b + root_d) / (2 * a))

    # map применяет чистую функцию к каждому y; кортежи объединяются без изменения.
    root_groups = tuple(map(x_roots_from_y, y_values))
    return d, tuple(sorted(set(root for group in root_groups for root in group)))


def main():
    arguments = sys.argv[1:4]
    coefficients = tuple(
        read_coefficient(name, arguments[index] if index < len(arguments) else None)
        for index, name in enumerate(("A", "B", "C"))
    )
    a, b, c = coefficients
    d, roots = solve(a, b, c)
    print(f"Уравнение: ({a})x⁴ + ({b})x² + ({c}) = 0")
    print(f"D = B² - 4AC = {d}")
    if a == 0:
        print("A = 0: уравнение вырожденное; дискриминант приведён по формуле.")
    match roots:
        case "all":
            print("Решение: любое действительное число.")
        case ():
            print("Действительных корней нет.")
        case _:
            for index, root in enumerate(roots, start=1):
                print(f"x{index} = {root}")


if __name__ == "__main__":
    main()
