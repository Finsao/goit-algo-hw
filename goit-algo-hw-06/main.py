from __future__ import annotations

import pickle
from collections import UserDict
from datetime import datetime, date, timedelta


# =========================
#  Persistence (pickle)
# =========================
DEFAULT_FILENAME = "addressbook.pkl"


def save_data(book, filename: str = DEFAULT_FILENAME):
    with open(filename, "wb") as f:
        pickle.dump(book, f)


def load_data(filename: str = DEFAULT_FILENAME):
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook()
    except (EOFError, pickle.UnpicklingError):
        # файл пошкоджений/порожній — почнемо з нової книги
        return AddressBook()


# =========================
#  Errors decorator
# =========================
def input_error(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except IndexError:
            return "Not enough arguments. Please check the command format."
        except ValueError as e:
            return str(e) if str(e) else "Invalid value."
        except KeyError:
            return "Contact not found."
        except TypeError:
            return "Invalid command format."
    return wrapper


# =========================
#  AddressBook classes
# =========================
class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        value = str(value)
        if not (value.isdigit() and len(value) == 10):
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value)


class Birthday(Field):
    """
    value: string DD.MM.YYYY (required)
    also stores parsed date in self.date for calculations
    """
    def __init__(self, value):
        value = str(value)
        try:
            dt = datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")
        super().__init__(value)
        self.date = dt


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones: list[Phone] = []
        self.birthday: Birthday | None = None

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        phone_obj = self.find_phone(phone)
        if phone_obj is None:
            raise ValueError("Phone not found.")
        self.phones.remove(phone_obj)

    def edit_phone(self, old_phone, new_phone):
        phone_obj = self.find_phone(old_phone)
        if phone_obj is None:
            raise ValueError("Old phone not found.")
        phone_obj.value = Phone(new_phone).value

    def find_phone(self, phone):
        for p in self.phones:
            if p.value == str(phone):
                return p
        return None

    def add_birthday(self, birthday):
        self.birthday = Birthday(birthday)

    def __str__(self):
        phones_str = "; ".join(p.value for p in self.phones)
        bday_str = self.birthday.value if self.birthday else "—"
        return f"Contact name: {self.name.value}, phones: {phones_str}, birthday: {bday_str}"


class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name: str) -> Record | None:
        return self.data.get(name)

    def delete(self, name: str):
        self.data.pop(name, None)

    def __str__(self):
        if not self.data:
            return "AddressBook is empty."
        return "\n".join(str(record) for record in self.data.values())

    def get_upcoming_birthdays(self) -> list[dict]:
        today = date.today()
        end_day = today + timedelta(days=7)
        result = []

        for record in self.data.values():
            if record.birthday is None:
                continue

            bday_date = record.birthday.date
            this_year_bday = date(today.year, bday_date.month, bday_date.day)

            if this_year_bday < today:
                this_year_bday = date(today.year + 1, bday_date.month, bday_date.day)

            if today <= this_year_bday <= end_day:
                congratulate_day = this_year_bday

                # перенос на понеділок, якщо вихідні
                if congratulate_day.weekday() == 5:      # Saturday
                    congratulate_day += timedelta(days=2)
                elif congratulate_day.weekday() == 6:    # Sunday
                    congratulate_day += timedelta(days=1)

                result.append({
                    "name": record.name.value,
                    "birthday": congratulate_day.strftime("%d.%m.%Y"),
                })

        result.sort(key=lambda x: (datetime.strptime(x["birthday"], "%d.%m.%Y").date(), x["name"]))
        return result


# =========================
#  CLI parsing + handlers
# =========================
def parse_input(user_input: str):
    parts = user_input.strip().split()
    if not parts:
        return "", []
    command = parts[0].lower()
    args = parts[1:]
    return command, args


@input_error
def add_contact(args, book: AddressBook):
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message


@input_error
def change_contact(args, book: AddressBook):
    name, old_phone, new_phone, *_ = args
    record = book.find(name)
    if record is None:
        raise KeyError
    record.edit_phone(old_phone, new_phone)
    return "Phone number updated."


@input_error
def show_phone(args, book: AddressBook):
    name, *_ = args
    record = book.find(name)
    if record is None:
        raise KeyError
    if not record.phones:
        return f"{name} has no phones."
    return "; ".join(p.value for p in record.phones)


@input_error
def show_all(book: AddressBook):
    return str(book)


@input_error
def add_birthday(args, book: AddressBook):
    name, bday, *_ = args
    record = book.find(name)
    if record is None:
        raise KeyError
    record.add_birthday(bday)
    return "Birthday added."


@input_error
def show_birthday(args, book: AddressBook):
    name, *_ = args
    record = book.find(name)
    if record is None:
        raise KeyError
    if record.birthday is None:
        return "Birthday is not set."
    return record.birthday.value


@input_error
def birthdays(book: AddressBook):
    upcoming = book.get_upcoming_birthdays()
    if not upcoming:
        return "No birthdays in the next 7 days."
    return "\n".join(f'{item["name"]}: {item["birthday"]}' for item in upcoming)


# =========================
#  Main loop (with save/load)
# =========================
def main():
    book = load_data()
    print("Welcome to the assistant bot!")

    try:
        while True:
            user_input = input("Enter a command: ")
            command, args = parse_input(user_input)

            if command in ["close", "exit"]:
                save_data(book)
                print("Good bye!")
                break

            elif command == "hello":
                print("How can I help you?")

            elif command == "add":
                print(add_contact(args, book))

            elif command == "change":
                print(change_contact(args, book))

            elif command == "phone":
                print(show_phone(args, book))

            elif command == "all":
                print(show_all(book))

            elif command == "add-birthday":
                print(add_birthday(args, book))

            elif command == "show-birthday":
                print(show_birthday(args, book))

            elif command == "birthdays":
                print(birthdays(book))

            elif command == "":
                continue

            else:
                print("Invalid command.")
    finally:
        # На випадок аварійного виходу (Ctrl+C тощо) — теж збережемо
        save_data(book)


if __name__ == "__main__":
    main()
