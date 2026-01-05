import json
import csv
import os
import re

DATA_FILE = "contacts_data.json"

def load_contacts():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    return {}

def save_contacts(contacts):
    with open(DATA_FILE, "w") as f:
        json.dump(contacts, f, indent=4)

def validate_phone(phone):
    pattern = r"^\+?\d{10,15}$"
    return re.match(pattern, phone)

def validate_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email)

def add_contact(contacts):
    name = input("Enter name: ").strip()
    if not name:
        print("❌ Name cannot be empty")
        return

    phone = input("Enter phone number: ").strip()
    if not validate_phone(phone):
        print("❌ Invalid phone number")
        return

    email = input("Enter email: ").strip()
    if not validate_email(email):
        print("❌ Invalid email")
        return

    address = input("Enter address: ").strip()
    group = input("Enter group (Friends/Work/Family): ").strip()

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address,
        "group": group
    }
    save_contacts(contacts)
    print("✅ Contact added successfully")

def search_contact(contacts):
    keyword = input("Enter name to search: ").lower()
    results = {k: v for k, v in contacts.items() if keyword in k.lower()}

    if not results:
        print("❌ No contacts found")
        return

    for i, (name, info) in enumerate(results.items(), start=1):
        print(f"{i}. {name}")
        print(f"   Phone: {info['phone']}")
        print(f"   Email: {info['email']}")
        print(f"   Address: {info['address']}")
        print(f"   Group: {info['group']}")

def update_contact(contacts):
    name = input("Enter contact name to update: ")
    if name not in contacts:
        print("❌ Contact not found")
        return

    phone = input("New phone (leave blank to keep same): ")
    email = input("New email (leave blank to keep same): ")
    address = input("New address (leave blank to keep same): ")
    group = input("New group (leave blank to keep same): ")

    if phone:
        if validate_phone(phone):
            contacts[name]["phone"] = phone
        else:
            print("❌ Invalid phone")
            return

    if email:
        if validate_email(email):
            contacts[name]["email"] = email
        else:
            print("❌ Invalid email")
            return

    if address:
        contacts[name]["address"] = address

    if group:
        contacts[name]["group"] = group

    save_contacts(contacts)
    print("✅ Contact updated")

def delete_contact(contacts):
    name = input("Enter contact name to delete: ")
    if name not in contacts:
        print("❌ Contact not found")
        return

    confirm = input(f"Are you sure you want to delete {name}? (y/n): ")
    if confirm.lower() == "y":
        del contacts[name]
        save_contacts(contacts)
        print("✅ Contact deleted")

def view_contacts(contacts):
    if not contacts:
        print("❌ No contacts available")
        return

    for name, info in contacts.items():
        print("----------------------------------")
        print(f"Name: {name}")
        print(f"Phone: {info['phone']}")
        print(f"Email: {info['email']}")
        print(f"Address: {info['address']}")
        print(f"Group: {info['group']}")

def export_to_csv(contacts):
    with open("contacts_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Phone", "Email", "Address", "Group"])
        for name, info in contacts.items():
            writer.writerow([name, info["phone"], info["email"], info["address"], info["group"]])
    print("✅ Contacts exported to CSV")

def show_statistics(contacts):
    stats = {}
    for info in contacts.values():
        grp = info["group"]
        stats[grp] = stats.get(grp, 0) + 1

    print(f"Total Contacts: {len(contacts)}")
    for g, c in stats.items():
        print(f"{g}: {c}")

def menu():
    contacts = load_contacts()

    while True:
        print("\nCONTACT MANAGEMENT SYSTEM")
        print("1. Add New Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. Export to CSV")
        print("7. View Statistics")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            update_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            view_contacts(contacts)
        elif choice == "6":
            export_to_csv(contacts)
        elif choice == "7":
            show_statistics(contacts)
        elif choice == "8":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice")

if __name__ == "__main__":
    menu()
