# Address Book — OOP Example in Python

This project demonstrates an **object-oriented structure** for managing an address book in Python.  
It includes classes for fields, records, and an address book container built using inheritance and composition.

---

## Structure Overview

| Class | Description |
|--------|--------------|
| **Field** | Base class for storing a single field value. |
| **Name** | Represents a contact’s name (mandatory field). |
| **Phone** | Represents a phone number with validation (must contain exactly 10 digits). |
| **Record** | Represents a single contact record containing a `Name` and one or more `Phone` objects. |
| **AddressBook** | A collection of `Record` objects. Inherits from `UserDict` for dictionary-like behavior. |

---

## Features

- Add, remove, edit, and search phone numbers within a record.
- Add, find, and delete records within the address book.
- Input validation for phone numbers (10 digits only).

---

## Example Usage

```python

# Create a new address book
book = AddressBook()

# Create a record for John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

# Add John's record to the address book
book.add_record(john_record)

# Create and add a record for Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

# Display all records
for name, record in book.data.items():
    print(record)

# Find and edit John's phone number
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Output: Contact name: John, phones: 1112223333; 5555555555

# Search for a specific phone number
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Output: John: 5555555555

# Delete Jane's record
book.delete("Jane")
print(book.find("Jane"))  # Output: None