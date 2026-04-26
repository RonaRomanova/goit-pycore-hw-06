from fields import Name, Phone


class Record:
    """Клас для зберігання інформації про контакт, включно з іменем та списком телефонів."""

    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        """Додавання телефону до контакту."""
        phone_obj = Phone(phone)
        if phone_obj in self.phones:
            raise ValueError("Телефон вже існує в контакті.")
        self.phones.append(phone_obj)

    def remove_phone(self, phone):
        """Видалення телефону зі списку контакту."""
        phone_obj = Phone(phone)
        if phone_obj not in self.phones:
            raise ValueError("Телефон не знайдено.")
        self.phones = [p for p in self.phones if p != phone_obj]

    def edit_phone(self, old_phone, new_phone):
        """Редагування існуючого телефону."""
        old_obj = Phone(old_phone)
        new_obj = Phone(new_phone)

        for index, phone_obj in enumerate(self.phones):
            if phone_obj == old_obj:
                if new_obj in self.phones and new_obj != old_obj:
                    raise ValueError("Новий номер вже існує в контакті.")
                self.phones[index] = new_obj
                return

        raise ValueError("Телефон не знайдено.")

    def find_phone(self, phone):
        """Пошук телефону в контакті."""
        phone_obj = Phone(phone)
        for p in self.phones:
            if p == phone_obj:
                return p.value
        raise ValueError("Телефон не знайдено.")

    def __str__(self):
        phones_str = '; '.join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones_str}"
