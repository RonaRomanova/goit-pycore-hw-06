import re

PHONE_REGEX = r"[^\d\+]"
DIGITS_ONLY_REGEX = r"[^\d]"
UKRAINE_COUNTRY_CODE = "380"
MIN_PHONE_DIGITS = 9
MAX_PHONE_DIGITS = 12
NORMALIZED_PHONE_LENGTH = 13


class Field:
    """Базовий клас для полів запису."""

    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """Клас для зберігання імені контакту. Обов'язкове поле."""
    pass


class Phone(Field):
    """Клас для зберігання номера телефону.
    Після нормалізації номер має формат +380XXXXXXXXX (13 символів).
    """

    def __init__(self, value: str) -> None:
        normalized = self.normalize_phone(value)
        super().__init__(normalized)

    def __eq__(self, other) -> bool:
        if isinstance(other, Phone):
            return self.value == other.value
        return False

    def __hash__(self) -> int:
        return hash(self.value)

    @staticmethod
    def normalize_phone(phone_number: str) -> str:
        """Нормалізує номер телефону."""
        cleaned = re.sub(PHONE_REGEX, "", phone_number)
        digits = re.sub(DIGITS_ONLY_REGEX, "", cleaned)

        if len(digits) < MIN_PHONE_DIGITS:
            raise ValueError(
                f"Номер телефону має містити не менше {MIN_PHONE_DIGITS} цифр "
                "(без урахування коду країни)."
            )

        if len(digits) > MAX_PHONE_DIGITS:
            raise ValueError(
                f"Номер телефону має містити не більше "
                f"{MAX_PHONE_DIGITS} цифр в форматі +{UKRAINE_COUNTRY_CODE}XXXXXXXXX."
            )

        if len(digits) == 12:
            if not digits.startswith(UKRAINE_COUNTRY_CODE):
                raise ValueError(
                    f"Номер з 12 цифр має починатися з коду {UKRAINE_COUNTRY_CODE}."
                )
            normalized = "+" + digits
        else:
            if len(digits) == 9 and digits.startswith("0"):
                raise ValueError(
                    "Локальний номер з 9 цифр не повинен починатися з 0."
                )
            if len(digits) == 10 and not digits.startswith("0"):
                raise ValueError(
                    "Номер з 10 цифр має починатися з 0 (наприклад, 0971234567)."
                )
            if len(digits) == 11 and not digits.startswith("80"):
                raise ValueError(
                    "Номер з 11 цифр має починатися з 80 (наприклад, 80971234567)."
                )

            local_number = digits[-9:]
            normalized = f"+{UKRAINE_COUNTRY_CODE}{local_number}"

        if len(normalized) != NORMALIZED_PHONE_LENGTH:
            raise ValueError(
                f"Внутрішня помилка нормалізації: отримано "
                f"{len(normalized)} символів замість {NORMALIZED_PHONE_LENGTH}."
            )

        return normalized
