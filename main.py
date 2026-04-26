"""Інтерактивний бот для керування адресною книгою."""

from address_book import AddressBook
from record import Record

# Список доступних команд
COMMANDS = {
    "hello": "hello - привіт",
    "add": "add <name> <phone> - створити контакт",
    "add_phone": "add_phone <name> <phone> - додати телефон існуючому контакту",
    "change_phone": "change_phone <name> <old_phone> <new_phone> - змінити телефон",
    "phone": "phone <name> - показати телефони контакту",
    "find": "find <name> - знайти контакт за ім'ям",
    "find_phone": "find_phone <phone> - знайти контакт за номером телефону",
    "delete_phone": "delete_phone <name> <phone> - видалити телефон з контакту",
    "delete": "delete <name> - видалити контакт",
    "all": "all - показати всі контакти",
    "help": "help - показати доступні команди",
    "exit": "exit - вихід",
}


def parse_input(user_input: str) -> tuple[str, list[str]]:
    """Розбиває введений рядок на команду та аргументи."""
    parts = user_input.strip().split()
    if not parts:
        return "", []
    command, *args = parts
    return command.lower(), args


def hello(*args):
    """Привіт користувачу."""
    return "Як я можу допомогти?"


def add_contact(args, book: AddressBook):
    """Створення нового контакту."""
    if len(args) < 2:
        return "Помилка: використовуйте 'add <name> <phone>'"

    name = args[0]
    phone = args[1]

    if book.find(name):
        return f"Контакт {name} вже існує. Використайте add_phone для додавання номера."

    try:
        record = Record(name)
        record.add_phone(phone)
        book.add_record(record)
        return f"Контакт {name} додано."
    except ValueError as e:
        return f"Помилка: {str(e)}"


def add_phone(args, book: AddressBook):
    """Додавання телефону до існуючого контакту."""
    if len(args) < 2:
        return "Помилка: використовуйте 'add_phone <name> <phone>'"

    name = args[0]
    phone = args[1]
    record = book.find(name)

    if not record:
        return f"Контакт {name} не знайдено."

    try:
        record.add_phone(phone)
        return f"Телефон додано до контакту {name}."
    except ValueError as e:
        return f"Помилка: {str(e)}"


def change_phone(args, book: AddressBook):
    """Зміна номера телефону у контакті."""
    if len(args) < 3:
        return "Помилка: використовуйте 'change_phone <name> <old_phone> <new_phone>'"

    name = args[0]
    old_phone = args[1]
    new_phone = args[2]
    record = book.find(name)

    if not record:
        return f"Контакт {name} не знайдено."

    try:
        record.edit_phone(old_phone, new_phone)
        return f"Номер телефону для {name} змінено на {new_phone}."
    except ValueError as e:
        return f"Помилка: {str(e)}"


def show_phone(args, book: AddressBook):
    """Показує телефони контакту."""
    if len(args) < 1:
        return "Помилка: використовуйте 'phone <name>'"

    name = args[0]
    record = book.find(name)

    if not record:
        return f"Контакт {name} не знайдено."

    if not record.phones:
        return f"У контакту {name} немає телефонів."

    phones = "; ".join(p.value for p in record.phones)
    return f"{name}: {phones}"


def find_contact(args, book: AddressBook):
    """Пошук контакту за іменем."""
    if len(args) < 1:
        return "Помилка: використовуйте 'find <name>'"

    name = args[0]
    record = book.find(name)

    if not record:
        return f"Контакт {name} не знайдено."

    return str(record)


def find_phone(args, book: AddressBook):
    """Пошук контакту за номером телефону."""
    if len(args) < 1:
        return "Помилка: використовуйте 'find_phone <phone>'"

    phone = args[0]
    matches = book.find_by_phone(phone)

    if not matches:
        return f"Контакт з номером {phone} не знайдено."

    result = [str(record) for record in matches]
    return "\n".join(result)


def show_all(args, book: AddressBook):
    """Показ всіх контактів."""
    if not book.data:
        return "Адресна книга порожня."

    results = [str(record) for record in sorted(book.data.values(), key=lambda item: item.name.value.lower())]
    return "\n".join(results)


def delete_contact(args, book: AddressBook):
    """Видалення контакту."""
    if len(args) < 1:
        return "Помилка: використовуйте 'delete <name>'"

    name = args[0]

    try:
        book.delete(name)
        return f"Контакт {name} видалено."
    except ValueError as e:
        return f"Помилка: {str(e)}"


def delete_phone(args, book: AddressBook):
    """Видалення телефону з контакту."""
    if len(args) < 2:
        return "Помилка: використовуйте 'delete_phone <name> <phone>'"

    name = args[0]
    phone = args[1]
    record = book.find(name)

    if not record:
        return f"Контакт {name} не знайдено."

    try:
        record.remove_phone(phone)
        if record.phones:
            return f"Телефон {phone} видалено з контакту {name}."
        return f"Телефон {phone} видалено. У контакту {name} більше немає телефонів."
    except ValueError as e:
        return f"Помилка: {str(e)}"


def show_help(*args):
    """Показ доступних команд."""
    return "Доступні команди:\n" + "\n".join(COMMANDS.values())


def main():
    """Головна функція бота."""
    book = AddressBook()

    print("Привіт, ласкаво просимо до бота контактів!")
    print("Введіть 'help' для список команд або 'exit' для виходу.\n")

    while True:
        try:
            user_input = input("Введіть команду: ")
        except (EOFError, KeyboardInterrupt):
            print("\nПовернення до головного меню.")
            break

        command, args = parse_input(user_input)

        if command == "exit":
            print("До побачення!")
            break
        elif command == "hello":
            print(hello())
        elif command == "add":
            print(add_contact(args, book))
        elif command == "add_phone":
            print(add_phone(args, book))
        elif command == "change_phone":
            print(change_phone(args, book))
        elif command == "phone":
            print(show_phone(args, book))
        elif command == "find":
            print(find_contact(args, book))
        elif command == "find_phone":
            print(find_phone(args, book))
        elif command == "delete_phone":
            print(delete_phone(args, book))
        elif command == "delete":
            print(delete_contact(args, book))
        elif command == "all":
            print(show_all(args, book))
        elif command == "help":
            print(show_help())
        elif command == "":
            continue
        else:
            print(f"Невідома команда: {command}. Введіть 'help' для список команд.")


if __name__ == "__main__":
    main()
