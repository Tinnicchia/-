"""Проверки правил предметной области из второй лабораторной."""

from datetime import date, timedelta

import pytest

from lab_python_oop.person import Person
from lab_python_oop.student_creator import StudentCreator
from lab_python_oop.teacher import Teacher
from lab_python_oop.student import Student


def student():
    return StudentCreator().create(
        surname="Иванов", first_name="Иван", patronymic="Олегович",
        birth_date=date(2006, 9, 15), course=2, group="ПИ-216",
    )


@pytest.mark.parametrize("on_date, expected", [
    (date(2026, 9, 14), 19),
    (date(2026, 9, 15), 20),
    (date(2026, 9, 16), 20),
    ("2026-09-15", 20),
])
def test_age(on_date, expected):
    assert student().calculate_age(on_date) == expected


def test_initials_with_and_without_patronymic():
    person = student()
    assert person.get_initials() == "И. О."
    person.patronymic = None
    assert person.get_initials() == "И."


@pytest.mark.parametrize("field, value", [
    ("surname", " "), ("first_name", ""), ("patronymic", " "),
    ("course", 0), ("course", True), ("course", 1.5), ("group", ""),
])
def test_invalid_assignment_preserves_old_value(field, value):
    person = student()
    previous = getattr(person, field)
    with pytest.raises(ValueError):
        setattr(person, field, value)
    assert getattr(person, field) == previous


def test_future_birth_date():
    with pytest.raises(ValueError, match="будущем"):
        Person("Иванов", "Иван", date.today() + timedelta(days=1))


def test_age_before_birth():
    with pytest.raises(ValueError, match="предшествует"):
        student().calculate_age(date(2000, 1, 1))


@pytest.mark.parametrize("value", ["2026-02-30", "20260915", "не дата"])
def test_invalid_date_string(value):
    with pytest.raises(ValueError):
        student().calculate_age(value)


def test_different_display_method_in_two_children():
    assert Student.display_info is not Person.display_info
    assert Teacher.display_info is Person.display_info
