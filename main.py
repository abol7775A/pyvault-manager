
import json
import os
import secrets
import string

FILE = "passwords.json"


def load_data():
    if not os.path.exists(FILE):
        return []

    try:
        with open(FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_data(data):
    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def generate_password(length=16):
    characters = string.ascii_letters + string.digits + "!@#$%&*"
    return "".join(secrets.choice(characters) for _ in range(length))


def add_account():
    data = load_data()

    website = input("Website or service: ").strip()
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if not website or not username or not password:
        print("All fields are required.")
        return

    data.append({
        "website": website,
        "username": username,
        "password": password
    })

    save_data(data)
    print("Account saved successfully!")


def show_accounts():
    data = load_data()

    if not data:
        print("No accounts found.")
        return

    for index, account in enumerate(data, start=1):
        print(f"\n{index}. {account['website']}")
        print(f"Username: {account['username']}")
        print(f"Password: {account['password']}")


def search_account():
    data = load_data()
    query = input("Search website: ").strip().lower()

    results = [
        account for account in data
        if query in account["website"].lower()
    ]

    if not results:
        print("No matching account found.")
        return

    for account in results:
        print("\nWebsite:", account["website"])
        print("Username:", account["username"])
        print("Password:", account["password"])


def delete_account():
    data = load_data()

    if not data:
        print("No accounts to delete.")
        return

    show_accounts()

    try:
        number = int(input("\nEnter account number: "))

        if 1 <= number <= len(data):
            removed = data.pop(number - 1)
            save_data(data)
            print(f"{removed['website']} deleted.")
        else:
            print("Invalid account number.")

    except ValueError:
        print("Please enter a valid number.")


def create_password():
    try:
        length = int(input("Password length (8-64): "))

        if not 8 <= length <= 64:
            print("Length must be between 8 and 64.")
            return

        password = generate_password(length)
        print("\nGenerated password:", password)

    except ValueError:
        print("Please enter a number.")


def menu():
    while True:
        print("\n" + "=" * 35)
        print("           PYVAULT")
        print("=" * 35)
        print("1. Add account")
        print("2. Show accounts")
        print("3. Search account")
        print("4. Delete account")
        print("5. Generate password")
        print("6. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            add_account()
        elif choice == "2":
            show_accounts()
        elif choice == "3":
            search_account()
        elif choice == "4":
            delete_account()
        elif choice == "5":
            create_password()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()
