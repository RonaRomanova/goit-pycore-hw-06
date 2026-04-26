"""Допоміжні функції для роботи з адресною книгою."""


def validate_phone_input(phone):
    """Валідація введеного номера телефону."""
    if not phone.strip():
        raise ValueError("Телефон не може бути порожнім.")
    if not phone.isdigit():
        raise ValueError("Телефон повинен містити тільки цифри.")
    if len(phone) != 10:
        raise ValueError("Телефон повинен мати рівно 10 цифр.")
    return True


def validate_name_input(name):
    """Валідація введеного імені."""
    if not name.strip():
        raise ValueError("Ім'я не може бути порожнім.")
    return True
