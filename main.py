import json
from datetime import date, datetime

try:
    with open("contacts.json", "r") as file:
        contacts = json.load(file)
except FileNotFoundError:
    contacts = []

while True:
    print("\n1. Add")
    print("2. Search")
    print("3. Delete")
    print("4. List")
    print("5. Next birthday")
    print("6. Exit")

    choice = input("Choose: ")

    if choice == "1":
        contact = {
            "name": input("Name: "),
            "phone": input("Phone: "),
            "birthday": input("Birthday (YYYY-MM-DD): "),
            "notes": input("Notes: ")
        }
        contacts.append(contact)

    elif choice == "2":
        name = input("Search name: ").lower()
        for c in contacts:
            if name in c["name"].lower():
                print(c)

    elif choice == "3":
        name = input("Name to delete: ").lower()
        contacts = [c for c in contacts if c["name"].lower() != name]

    elif choice == "4":
        for c in sorted(contacts, key=lambda x: x["name"].lower()):
            print(c)

    elif choice == "5":
        today = date.today()
        for c in contacts:
            b = datetime.strptime(c["birthday"], "%Y-%m-%d").date()
            next_day = b.replace(year=today.year)
            if next_day < today:
                next_day = next_day.replace(year=today.year + 1)
            print(c["name"], (next_day - today).days, "days")

    elif choice == "6":
        break

    with open("contacts.json", "w") as file:
        json.dump(contacts, file, indent=2)