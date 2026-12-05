"""Класс студента."""

from datetime import date
from typing import overload

from ._validation import require_text
from .person import Person


class Student(Person):
    """Дополняет данные персоны номером курса и учебной группой."""

    def __init__(
        self,
        surname: str,
        first_name: str,
        birth_date: date,
        course: int,
        group: str,
        patronymic: str | None = None,
    ) -> None:
        super().__init__(surname, first_name, birth_date, patronymic)
        self.course = course
        self.group = group

    @property
    def course(self) -> int:
        """Положительный номер курса."""
        return self.__course

    @course.setter
    def course(self, value: int) -> None:
        if type(value) is not int or value < 1:
            raise ValueError("Номер курса должен быть положительным целым числом.")
        self.__course = value

    @property
    def group(self) -> str:
        """Обозначение учебной группы."""
        return self.__group

    @group.setter
    def group(self, value: str) -> None:
        self.__group = require_text(value, "Группа")

    @overload
    def calculate_age(self, on_date: date | None = None) -> int: ...

    @overload
    def calculate_age(self, on_date: str) -> int: ...

    def calculate_age(self, on_date: date | str | None = None) -> int:
        """Также принимает дату в виде строки ГГГГ-ММ-ДД."""
        if isinstance(on_date, str):
            try:
                parsed_date = date.fromisoformat(on_date)
            except ValueError:
                raise ValueError("Введите дату в формате ГГГГ-ММ-ДД.") from None
            if on_date != parsed_date.isoformat():
                raise ValueError("Введите дату в формате ГГГГ-ММ-ДД.")
            on_date = parsed_date
        return super().calculate_age(on_date)

    def display_info(self) -> None:
        """Добавляет заголовок к общему выводу."""
        print("Карточка студента")
        super().display_info()

    def __str__(self) -> str:
        """Добавляет курс и группу к общим характеристикам."""
        return f"{super().__str__()}\nКурс: {self.course}\nГруппа: {self.group}"
