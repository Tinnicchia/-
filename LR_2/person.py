"""Базовый класс персоны."""

from datetime import date

from ._validation import require_text


class Person:
    """Хранит имя и дату рождения, вычисляет возраст и инициалы."""

    def __init__(
        self,
        surname: str,
        first_name: str,
        birth_date: date,
        patronymic: str | None = None,
    ) -> None:
        # Используем сеттеры, чтобы проверка работала и при создании объекта.
        self.surname = surname
        self.first_name = first_name
        self.patronymic = patronymic
        self.birth_date = birth_date

    @property
    def surname(self) -> str:
        """Фамилия."""
        return self.__surname

    @surname.setter
    def surname(self, value: str) -> None:
        self.__surname = require_text(value, "Фамилия")

    @property
    def first_name(self) -> str:
        """Имя."""
        return self.__first_name

    @first_name.setter
    def first_name(self, value: str) -> None:
        self.__first_name = require_text(value, "Имя")

    @property
    def patronymic(self) -> str | None:
        """Отчество, если оно есть."""
        return self.__patronymic

    @patronymic.setter
    def patronymic(self, value: str | None) -> None:
        self.__patronymic = None if value is None else require_text(value, "Отчество")

    @property
    def birth_date(self) -> date:
        """Календарная дата рождения."""
        return self.__birth_date

    @birth_date.setter
    def birth_date(self, value: date) -> None:
        if type(value) is not date:
            raise TypeError("Дата рождения должна быть объектом datetime.date.")
        if value > date.today():
            raise ValueError("Дата рождения не может быть в будущем.")
        self.__birth_date = value

    def calculate_age(self, on_date: date | None = None) -> int:
        """Возвращает число полных лет на указанную дату или на сегодня."""
        current = date.today() if on_date is None else on_date
        if type(current) is not date:
            raise TypeError("Дата расчёта должна быть объектом datetime.date.")
        if current < self.birth_date:
            raise ValueError("Дата расчёта предшествует дате рождения.")

        years = current.year - self.birth_date.year
        if (current.month, current.day) < (self.birth_date.month, self.birth_date.day):
            years -= 1
        return years

    def get_initials(self) -> str:
        """Возвращает инициалы имени и отчества, когда оно указано."""
        initials = f"{self.first_name[0].upper()}."
        if self.patronymic is not None:
            initials += f" {self.patronymic[0].upper()}."
        return initials

    def display_info(self) -> None:
        """Печатает характеристики объекта в консоли."""
        print(self)

    def __str__(self) -> str:
        """Формирует строку с общими характеристиками."""
        full_name = " ".join(filter(None, (self.surname, self.first_name, self.patronymic)))
        return f"ФИО: {full_name}\nДата рождения: {self.birth_date:%d.%m.%Y}"
