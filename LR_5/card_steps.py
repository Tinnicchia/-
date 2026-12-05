"""Действия для русскоязычных BDD-сценариев."""

from contextlib import redirect_stdout
from datetime import date
from io import StringIO

from behave import given, when, then

from lab_python_oop.basic_person_creator import BasicPersonCreator
from lab_python_oop.head_creator import HeadCreator
from lab_python_oop.student_creator import StudentCreator
from lab_python_oop.teacher_creator import TeacherCreator


@given('выбран создатель "{name}"')
def choose_creator(context, name):
    creators = {
        "BasicPersonCreator": (BasicPersonCreator, {}),
        "StudentCreator": (StudentCreator, {"course": 2, "group": "ПИ-216"}),
        "TeacherCreator": (TeacherCreator, {"department": "Информатика", "subject": "Python"}),
        "HeadCreator": (HeadCreator, {
            "department": "Информатика", "subject": "Python",
            "academic_degree": "кандидат наук",
        }),
    }
    creator_class, extra = creators[name]
    context.creator = creator_class()
    context.data = {
        "surname": "Иванов", "first_name": "Иван", "patronymic": "Олегович",
        "birth_date": date(2006, 9, 15), **extra,
    }


@when("создаётся карточка с корректными данными")
def create_card(context):
    context.person = context.creator.create(**context.data)


@then('получен объект класса "{name}"')
def check_type(context, name):
    assert type(context.person).__name__ == name


@then('инициалы равны "{expected}"')
def check_initials(context, expected):
    assert context.person.get_initials() == expected


@given('создан студент с датой рождения "{birth_date}"')
def given_student(context, birth_date):
    choose_creator(context, "StudentCreator")
    context.data["birth_date"] = date.fromisoformat(birth_date)
    create_card(context)


@when('вычисляется возраст на "{on_date}"')
def calculate_age(context, on_date):
    context.age = context.person.calculate_age(on_date)


@then("возраст равен {expected:d}")
def check_age(context, expected):
    assert context.age == expected


@when("создаётся студент с курсом {course:d}")
def create_invalid_student(context, course):
    context.data["course"] = course
    context.error = None
    try:
        create_card(context)
    except ValueError as error:
        context.error = error


@then("появляется ошибка о номере курса")
def check_course_error(context):
    assert isinstance(context.error, ValueError)
    assert "курса" in str(context.error)


@when("выводится карточка с корректными данными")
def display_card(context):
    output = StringIO()
    with redirect_stdout(output):
        context.person = context.creator.display_card(**context.data)
    context.output = output.getvalue()


@then('вывод содержит "{text}"')
def check_output(context, text):
    assert text in context.output
