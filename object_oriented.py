"""Лабораторная работа № 1. Объектно-ориентированный вариант."""

import math
import sys


class BiquadraticEquation:
    """Уравнение a*x⁴ + b*x² + c = 0."""

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    @staticmethod
    def read_coefficient(name, argument=None):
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

    @classmethod
    def from_arguments(cls, arguments):
        values = []
        for index, name in enumerate(("A", "B", "C")):
            argument = arguments[index] if index < len(arguments) else None
            values.append(cls.read_coefficient(name, argument))
        return cls(*values)

    def discriminant(self):
        return self.b ** 2 - 4 * self.a * self.c

    @staticmethod
    def roots_from_y(y):
        if y < 0:
            return []
        if y == 0:
            return [0.0]
        x = math.sqrt(y)
        return [-x, x]

    def solve(self):
        if self.a == 0:
            if self.b == 0:
                return "all" if self.c == 0 else []
            return self.roots_from_y(-self.c / self.b)

        d = self.discriminant()
        if d < 0:
            return []
        if d == 0:
            y_values = [-self.b / (2 * self.a)]
        else:
            root_d = math.sqrt(d)
            y_values = [(-self.b - root_d) / (2 * self.a),
                        (-self.b + root_d) / (2 * self.a)]

        roots = []
        for y in y_values:
            roots.extend(self.roots_from_y(y))
        return sorted(set(roots))

    def print_result(self):
        print(f"Уравнение: ({self.a})x⁴ + ({self.b})x² + ({self.c}) = 0")
        print(f"D = B² - 4AC = {self.discriminant()}")
        if self.a == 0:
            print("A = 0: уравнение вырожденное; дискриминант приведён по формуле.")
        roots = self.solve()
        if roots == "all":
            print("Решение: любое действительное число.")
        elif not roots:
            print("Действительных корней нет.")
        else:
            for index, root in enumerate(roots, start=1):
                print(f"x{index} = {root}")


if __name__ == "__main__":
    equation = BiquadraticEquation.from_arguments(sys.argv[1:4])
    equation.print_result()
