from collections import UserDict


class AddressBook(UserDict):
    """Клас для зберігання записів та керування ними."""

    def add_record(self, record):
        """Додавання запису до адресної книги."""
        self.data[record.name.value.lower()] = record

    def find(self, name):
        """Пошук запису за іменем."""
        return self.data.get(name.lower())

    def delete(self, name):
        """Видалення запису за іменем."""
        key = name.lower()
        if key in self.data:
            del self.data[key]
        else:
            raise ValueError("Запис не знайдено.")

    def find_by_phone(self, phone):
        """Пошук контактів за номером телефону."""
        matches = []
        for record in self.data.values():
            try:
                if record.find_phone(phone):
                    matches.append(record)
            except ValueError:
                continue
        return matches
