"""Тесты фабричного метода, написанные до его реализации."""

from datetime import date

import pytest

from lab_python_oop.basic_person_creator import BasicPersonCreator
from lab_python_oop.department_head import DepartmentHead
from lab_python_oop.head_creator import HeadCreator
from lab_python_oop.person import Person
from lab_python_oop.person_creator import PersonCreator
from lab_python_oop.student import Student
from lab_python_oop.student_creator import StudentCreator
from lab_python_oop.teacher import Teacher
from lab_python_oop.teacher_creator import TeacherCreator


def common_data():
    return {
        "surname": "Иванов",
        "first_name": "Иван",
        "birth_date": date(2006, 9, 15),
        "patronymic": "Олегович",
    }


@pytest.mark.parametrize(
    "creator_class, product_class, extra",
    [
        (BasicPersonCreator, Person, {}),
        (StudentCreator, Student, {"course": 2, "group": "ПИ-216"}),
        (TeacherCreator, Teacher, {"department": "Информатика", "subject": "Python"}),
        (HeadCreator, DepartmentHead, {
            "department": "Информатика",
            "subject": "Python",
            "academic_degree": "кандидат наук",
        }),
    ],
)
def test_creator_returns_expected_object(creator_class, product_class, extra):
    data = {**common_data(), **extra}
    person = creator_class().create(**data)
    assert type(person) is product_class
    for field, value in data.items():
        assert getattr(person, field) == value


def test_repeated_creation_produces_independent_objects():
    creator = StudentCreator()
    data = {**common_data(), "course": 2, "group": "ПИ-216"}
    first = creator.create(**data)
    second = creator.create(**data)
    first.group = "ПИ-217"
    assert first is not second
    assert second.group == "ПИ-216"


def test_invalid_course_is_rejected_by_factory():
    with pytest.raises(ValueError, match="курса"):
        StudentCreator().create(**common_data(), course=0, group="ПИ-216")


def test_common_algorithm_calls_factory_method(capsys):
    student = StudentCreator().display_card(
        **common_data(), course=2, group="ПИ-216"
    )
    output = capsys.readouterr().out
    assert isinstance(student, Student)
    assert "Карточка студента" in output
    assert "ПИ-216" in output
    assert "И. О." in output
    assert "Показатель" in output


def test_abstract_creator_cannot_be_instantiated():
    with pytest.raises(TypeError):
        PersonCreator()
