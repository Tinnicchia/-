"""Создатель объектов Person."""

from .person_creator import PersonCreator
from .person import Person


class BasicPersonCreator(PersonCreator):
    """Создаёт объект Person через фабричный метод."""

    def create(self, **data) -> Person:
        """Передаёт данные конструктору выбранного класса."""
        return Person(**data)
