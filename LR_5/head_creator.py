"""Создатель объектов DepartmentHead."""

from .person_creator import PersonCreator
from .department_head import DepartmentHead


class HeadCreator(PersonCreator):
    """Создаёт объект DepartmentHead через фабричный метод."""

    def create(self, **data) -> DepartmentHead:
        """Передаёт данные конструктору выбранного класса."""
        return DepartmentHead(**data)
