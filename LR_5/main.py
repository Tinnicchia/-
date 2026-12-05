"""Лабораторная работа № 5. Фабричный метод, вариант 16."""

import argparse
from datetime import date

from lab_python_oop.basic_person_creator import BasicPersonCreator
from lab_python_oop.head_creator import HeadCreator
from lab_python_oop.student import Student
from lab_python_oop.student_creator import StudentCreator
from lab_python_oop.teacher_creator import TeacherCreator


def main() -> None:
    parser = argparse.ArgumentParser(description="Карточки персон. Вариант 16.")
    parser.add_argument("--demo", action="store_true", help="показать все четыре карточки")
    args = parser.parse_args()

    # Храним создателей и данные. Сам объект появится внутри display_card().
    examples = {
        "1": (
            "Персона", BasicPersonCreator(),
            dict(surname="Соколова", first_name="Анна",
                 birth_date=date(1998, 11, 12), patronymic="Игоревна"),
        ),
        "2": (
            "Студент", StudentCreator(),
            dict(surname="Иванов", first_name="Иван",
                 birth_date=date(2006, 9, 15), patronymic="Олегович",
                 course=2, group="ПИ-216"),
        ),
        "3": (
            "Преподаватель", TeacherCreator(),
            dict(surname="Петрова", first_name="Мария",
                 birth_date=date(1984, 12, 20), patronymic="Сергеевна",
                 department="Прикладная информатика", subject="Программирование"),
        ),
        "4": (
            "Заведующий кафедрой", HeadCreator(),
            dict(surname="Смирнов", first_name="Алексей",
                 birth_date=date(1975, 6, 3), patronymic="Андреевич",
                 department="Прикладная информатика", subject="Базы данных",
                 academic_degree="доктор технических наук"),
        ),
    }

    print("Лабораторная работа № 5. Шаблоны проектирования и тестирование. Вариант 16")
    if args.demo:
        for role, creator, data in examples.values():
            show_example(role, creator, data)
        return

    while True:
        print("\nВыберите карточку")
        for number, (role, _, _) in examples.items():
            print(f"{number} — {role}")
        print("0 — Выход")
        try:
            choice = input("Ваш выбор: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if choice == "0":
            return
        if choice not in examples:
            print("Введите число от 0 до 4.")
            continue
        show_example(*examples[choice])


def show_example(role, creator, data) -> None:
    """Общий вызов для любого создателя демонстрирует полиморфизм."""
    print(f"\n{role}. Создатель: {type(creator).__name__}")
    person = creator.display_card(**data)
    if isinstance(person, Student):
        print("Возраст на 03.12.2026 (date):", person.calculate_age(date(2026, 12, 3)))
        print("Возраст на 03.12.2026 (строка):", person.calculate_age("2026-12-03"))


if __name__ == "__main__":
    main()
