"""Консольная демонстрация классов, вариант 16."""

from datetime import date

from tabulate import tabulate

from lab_python_oop.department_head import DepartmentHead
from lab_python_oop.person import Person
from lab_python_oop.student import Student
from lab_python_oop.teacher import Teacher


def main() -> None:
    people = {
        "1": (
            "Персона",
            Person("Соколова", "Анна", date(1998, 11, 12), "Игоревна"),
        ),
        "2": (
            "Студент",
            Student("Иванов", "Иван", date(2006, 9, 15), 2, "ПИ-216", "Олегович"),
        ),
        "3": (
            "Преподаватель",
            Teacher(
                "Петрова", "Мария", date(1984, 12, 20),
                "Прикладная информатика", "Программирование", "Сергеевна",
            ),
        ),
        "4": (
            "Заведующий кафедрой",
            DepartmentHead(
                "Смирнов", "Алексей", date(1975, 6, 3),
                "Прикладная информатика", "Базы данных",
                "доктор технических наук", "Андреевич",
            ),
        ),
    }

    print("Лабораторная работа № 2. Вариант 16")
    while True:
        print("\nВыберите тип объекта")
        for number, (role, _) in people.items():
            print(f"{number} — {role}")
        print("0 — Выход")

        try:
            choice = input("Ваш выбор: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if choice == "0":
            break
        if choice not in people:
            print("Введите число от 0 до 4.")
            continue

        role, person = people[choice]
        print(f"\n{role}")
        person.display_info()

        rows = [
            ("Возраст (полных лет)", person.calculate_age()),
            ("Инициалы", person.get_initials()),
        ]
        if isinstance(person, Student):
            # Фиксированная дата показывает, что метод принимает два типа аргумента.
            reference_date = date(2026, 12, 3)
            rows.extend([
                ("Возраст на 03.12.2026 (объект date)", person.calculate_age(reference_date)),
                ("Возраст на 03.12.2026 (строка)", person.calculate_age(reference_date.isoformat())),
            ])
        print(tabulate(rows, headers=("Показатель", "Значение"), tablefmt="grid"))


if __name__ == "__main__":
    main()
