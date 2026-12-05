"""Общий создатель карточек. Шаблон «Фабричный метод»."""

from abc import ABC, abstractmethod

from tabulate import tabulate

from .person import Person


class PersonCreator(ABC):
    """Наследники выбирают класс создаваемой персоны."""

    @abstractmethod
    def create(self, **data) -> Person:
        """Фабричный метод: создать персону из переданных данных."""
        raise NotImplementedError

    def display_card(self, **data) -> Person:
        """Общий алгоритм использует фабричный метод наследника."""
        person = self.create(**data)
        person.display_info()
        print(tabulate(
            [
                ("Возраст (полных лет)", person.calculate_age()),
                ("Инициалы", person.get_initials()),
            ],
            headers=("Показатель", "Значение"),
            tablefmt="grid",
        ))
        return person
