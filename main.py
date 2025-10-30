from collections import UserDict


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    def __init__(self, name):
        super().__init__(name)


class Phone(Field):
    def __init__(self, phone):
        if not (isinstance(phone, str) and phone.isdigit() and len(phone) == 10):
            raise ValueError("Error: the phone format is incorrect")

        super().__init__(phone)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones: list[Phone] = []

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

    def add_phone(self, phone):
        if any(p.value == phone for p in self.phones):
            raise ValueError("Error: phone already exists")

        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        target_phone = self.find_phone(phone)

        if not target_phone:
            raise ValueError("Error: phone not found")

        self.phones.remove(target_phone)

    def edit_phone(self, old_phone, new_phone):
        phone = self.find_phone(old_phone)

        if not phone:
            raise ValueError("Error: old phone not found")

        if phone:
            validated_phone = Phone(new_phone)
            phone.value = validated_phone.value

    def find_phone(self, phone):
        return next((p for p in self.phones if p.value == phone), None)


class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        self.data.pop(name, None)
