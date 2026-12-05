"""Создатель объектов Teacher."""

from .person_creator import PersonCreator
from .teacher import Teacher


class TeacherCreator(PersonCreator):
    """Создаёт объект Teacher через фабричный метод."""

    def create(self, **data) -> Teacher:
        """Передаёт данные конструктору выбранного класса."""
        return Teacher(**data)
