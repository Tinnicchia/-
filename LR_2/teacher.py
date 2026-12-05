"""Класс преподавателя."""

from datetime import date

from ._validation import require_text
from .person import Person


class Teacher(Person):
    """Дополняет данные персоны названием кафедры и дисциплины."""

    def __init__(
        self,
        surname: str,
        first_name: str,
        birth_date: date,
        department: str,
        subject: str,
        patronymic: str | None = None,
    ) -> None:
        super().__init__(surname, first_name, birth_date, patronymic)
        self.department = department
        self.subject = subject

    @property
    def department(self) -> str:
        """Название кафедры."""
        return self.__department

    @department.setter
    def department(self, value: str) -> None:
        self.__department = require_text(value, "Кафедра")

    @property
    def subject(self) -> str:
        """Название преподаваемой дисциплины."""
        return self.__subject

    @subject.setter
    def subject(self, value: str) -> None:
        self.__subject = require_text(value, "Дисциплина")

    def __str__(self) -> str:
        """Добавляет кафедру и дисциплину к общим характеристикам."""
        return f"{super().__str__()}\nКафедра: {self.department}\nДисциплина: {self.subject}"
