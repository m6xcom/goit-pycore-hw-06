from collections import UserDict

class PhoneLengthError(Exception):
    pass

class PhoneNotFoundError(Exception):
    pass

def verify_length(value):
    if not (value.isdigit() and len(value) == 10):
        raise PhoneLengthError("Phone number must contain exactly 10 digits")

def check_if_phone_exist(obj,value):
    for phone in obj.phones:
        if phone.value == value:
            return phone

    raise PhoneNotFoundError(f"Phone number {value} not found")

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        try:
            verify_length(value)
        except PhoneLengthError as e:
            print(f"Виняток: {e}")
        super().__init__(value)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        try:
            phone_obj = check_if_phone_exist(self, phone)
            self.phones.remove(phone_obj)
        except PhoneNotFoundError as e:
            print(f"Виняток: {e}")

    def edit_phone(self, old_phone, new_phone):
        try:
            phone_obj = check_if_phone_exist(self, old_phone)
            new_phone_obj = Phone(new_phone)
            phone_obj.value = new_phone_obj.value
        except PhoneNotFoundError as e:
            print(f"Виняток: {e}")

    def find_phone(self, phone):
        for phone_obj in self.phones:
            if phone_obj.value == phone:
                return phone_obj

        return None

    def __str__(self):
        phones = "; ".join(phone.value for phone in self.phones)

        return f"Contact name: {self.name.value}, phones: {phones}"


class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            del self.data[name]


# Створення нової адресної книги
book = AddressBook()

# Створення запису для John
john_record = Record("John")
john_record.add_phone("12345678901")
john_record.add_phone("5555555555")

# Додавання запису John до адресної книги
book.add_record(john_record)

# Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

# Виведення всіх записів у книзі
for name, record in book.data.items():
    print(record)

# Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

# Пошук конкретного телефону в записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

# Видалення запису Jane
book.delete("Jane")

for name, record in book.data.items():
    print(record)
