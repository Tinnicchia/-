"""Лабораторная работа № 1. Процедурный вариант."""

import math
import sys


def read_coefficient(name, argument=None):
    """Читает коэффициент, повторяя ввод после некорректного значения."""
    value_text = argument
    while True:
        if value_text is None:
            value_text = input(f"Введите {name}: ")
        try:
            value = float(value_text)
            if math.isfinite(value):
                return value
        except ValueError:
            pass
        print(f"Некорректное значение {name}: {value_text!r}. Повторите ввод.")
        value_text = None


def x_roots_from_y(y):
    """Преобразует неотрицательный корень y = x² в корни x."""
    if y < 0:
        return []
    if y == 0:
        return [0.0]
    x = math.sqrt(y)
    return [-x, x]


def solve(a, b, c):
    """Решает a*x⁴ + b*x² + c = 0; возвращает D и множество решений."""
    d = b * b - 4 * a * c

    if a == 0:
        if b == 0:
            return d, "all" if c == 0 else []
        return d, x_roots_from_y(-c / b)

    if d < 0:
        return d, []
    if d == 0:
        y_values = [-b / (2 * a)]
    else:
        root_d = math.sqrt(d)
        y_values = [(-b - root_d) / (2 * a), (-b + root_d) / (2 * a)]

    roots = []
    for y in y_values:
        roots.extend(x_roots_from_y(y))
    return d, sorted(set(roots))


def main():
    arguments = sys.argv[1:4]
    names = ("A", "B", "C")
    coefficients = []
    for index, name in enumerate(names):
        argument = arguments[index] if index < len(arguments) else None
        coefficients.append(read_coefficient(name, argument))

    a, b, c = coefficients
    d, roots = solve(a, b, c)
    print(f"Уравнение: ({a})x⁴ + ({b})x² + ({c}) = 0")
    print(f"D = B² - 4AC = {d}")
    if a == 0:
        print("A = 0: уравнение вырожденное; дискриминант приведён по формуле.")
    if roots == "all":
        print("Решение: любое действительное число.")
    elif not roots:
        print("Действительных корней нет.")
    else:
        for index, root in enumerate(roots, start=1):
            print(f"x{index} = {root}")


if __name__ == "__main__":
    main()
