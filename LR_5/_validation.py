"""Общая проверка текстовых полей."""


def require_text(value: str, field: str) -> str:
    """Убирает пробелы по краям и проверяет, что текст заполнен."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'Поле «{field}» должно содержать непустой текст.')
    return value.strip()
