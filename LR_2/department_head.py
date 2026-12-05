"""Класс заведующего кафедрой."""

from datetime import date

from ._validation import require_text
from .teacher import Teacher


class DepartmentHead(Teacher):
    """Дополняет данные преподавателя названием учёной степени."""

    def __init__(
        self,
        surname: str,
        first_name: str,
        birth_date: date,
        department: str,
        subject: str,
        academic_degree: str,
        patronymic: str | None = None,
    ) -> None:
        super().__init__(surname, first_name, birth_date, department, subject, patronymic)
        self.academic_degree = academic_degree

    @property
    def academic_degree(self) -> str:
        """Название учёной степени."""
        return self.__academic_degree

    @academic_degree.setter
    def academic_degree(self, value: str) -> None:
        self.__academic_degree = require_text(value, "Учёная степень")

    def __str__(self) -> str:
        """Добавляет учёную степень к характеристикам преподавателя."""
        return f"{super().__str__()}\nУчёная степень: {self.academic_degree}"
