"""Создатель объектов Student."""

from .person_creator import PersonCreator
from .student import Student


class StudentCreator(PersonCreator):
    """Создаёт объект Student через фабричный метод."""

    def create(self, **data) -> Student:
        """Передаёт данные конструктору выбранного класса."""
        return Student(**data)
