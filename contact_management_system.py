import re
import json

# ANSI color codes for terminal
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"

contacts = {}

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

def validate_phone(phone):
    pattern = r'^\d{3}-\d{3}-\d{4}$'
    return re.match(pattern, phone)

def add_contact(contacts):
    email = input(f"{CYAN}Enter email (unique): {RESET}")
    if not validate_email(email):
        print(f"{RED}Invalid email format!{RESET}")
        return
    if email in contacts:
        print(f"{RED}Contact already exists!{RESET}")
        return
    name = input(f"{CYAN}Enter name: {RESET}")
    phone = input(f"{CYAN}Enter phone (123-456-7890): {RESET}")
    if not validate_phone(phone):
        print(f"{RED}Invalid phone number format!{RESET}")
        return
    address = input(f"{CYAN}Enter address: {RESET}")
    notes = input(f"{CYAN}Enter notes: {RESET}")
    contacts[email] = {"name": name, "phone": phone, "email": email, "address": address, "notes": notes}
    print(f"{GREEN}Contact {name} added successfully!{RESET}")

def edit_contact(contacts):
    email = input(f"{CYAN}Enter email of contact to edit: {RESET}")
    if email not in contacts:
        print(f"{RED}Contact not found!{RESET}")
        return
    print("Leave blank to keep existing value.")
    name = input(f"Name [{contacts[email]['name']}]: ") or contacts[email]['name']
    phone = input(f"Phone [{contacts[email]['phone']}]: ") or contacts[email]['phone']
    if phone and not validate_phone(phone):
        print(f"{RED}Invalid phone number format!{RESET}")
        return
    address = input(f"Address [{contacts[email]['address']}]: ") or contacts[email]['address']
    notes = input(f"Notes [{contacts[email]['notes']}]: ") or contacts[email]['notes']
    contacts[email].update({"name": name, "phone": phone, "address": address, "notes": notes})
    print(f"{GREEN}Contact {name} updated successfully!{RESET}")

def delete_contact(contacts):
    email = input(f"{CYAN}Enter email of contact to delete: {RESET}")
    if email in contacts:
        del contacts[email]
        print(f"{GREEN}Contact deleted successfully!{RESET}")
    else:
        print(f"{RED}Contact not found!{RESET}")

def search_contact(contacts):
    query = input(f"{CYAN}Enter name or email to search: {RESET}").lower()
    found = False
    for c in contacts.values():
        if query in c['name'].lower() or query in c['email'].lower():
            display_contact(c)
            found = True
    if not found:
        print(f"{RED}No contacts found.{RESET}")

def display_contacts(contacts):
    if not contacts:
        print(f"{YELLOW}No contacts to display.{RESET}")
        return
    print(f"{GREEN}All Contacts:{RESET}")
    for c in contacts.values():
        display_contact(c)

def display_contact(c):
    print(f"{CYAN}{'-'*40}{RESET}")
    print(f"{YELLOW}Name: {RESET}{c['name']}")
    print(f"{YELLOW}Email: {RESET}{c['email']}")
    print(f"{YELLOW}Phone: {RESET}{c['phone']}")
    print(f"{YELLOW}Address: {RESET}{c['address']}")
    print(f"{YELLOW}Notes: {RESET}{c['notes']}")
    print(f"{CYAN}{'-'*40}{RESET}")

def export_contacts(contacts):
    with open("contacts.txt", "w") as f:
        json.dump(contacts, f, indent=4)
    print(f"{GREEN}Contacts exported to contacts.txt{RESET}")

def import_contacts(contacts):
    try:
        with open("contacts.txt", "r") as f:
            imported = json.load(f)
            contacts.update(imported)
        print(f"{GREEN}Contacts imported successfully!{RESET}")
    except FileNotFoundError:
        print(f"{RED}contacts.txt not found!{RESET}")

def main():
    while True:
        print(f"""
{CYAN}Welcome to the Contact Management System!{RESET}
{YELLOW}Menu:{RESET}
1. Add a new contact
2. Edit an existing contact
3. Delete a contact
4. Search for a contact
5. Display all contacts
6. Export contacts to a text file
7. Import contacts from a text file
8. Quit
""")
        choice = input(f"{CYAN}Select an option (1-8): {RESET}")
        try:
            if choice == "1":
                add_contact(contacts)
            elif choice == "2":
                edit_contact(contacts)
            elif choice == "3":
                delete_contact(contacts)
            elif choice == "4":
                search_contact(contacts)
            elif choice == "5":
                display_contacts(contacts)
            elif choice == "6":
                export_contacts(contacts)
            elif choice == "7":
                import_contacts(contacts)
            elif choice == "8":
                print(f"{GREEN}Goodbye!{RESET}")
                break
            else:
                print(f"{RED}Invalid option! Please select 1-8.{RESET}")
        except Exception as e:
            print(f"{RED}An error occurred: {e}{RESET}")

if __name__ == "__main__":
    main()
