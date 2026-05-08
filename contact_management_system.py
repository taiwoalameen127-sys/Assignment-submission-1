# ENHANCED CONTACT MANAGEMENT SYSTEM
# Features: Save, Display, Find, Update, and Remove Contacts
# Data Persistence: Contacts are saved to JSON file

import json
import os
import re

CONTACTS_FILE = "contacts.json"
contact_list = []


# ==================== FILE OPERATIONS ====================

def load_from_file():
    """Load contacts from JSON file on startup."""
    global contact_list
    if os.path.exists(CONTACTS_FILE):
        try:
            with open(CONTACTS_FILE, "r") as f:
                contact_list = json.load(f)
                print(f"\n✓ Loaded {len(contact_list)} contact(s) from file.\n")
        except (json.JSONDecodeError, IOError):
            print("\n⚠ Error loading contacts file. Starting fresh.\n")
            contact_list = []
    else:
        contact_list = []


def save_to_file():
    """Save contacts to JSON file."""
    try:
        with open(CONTACTS_FILE, "w") as f:
            json.dump(contact_list, f, indent=2)
    except IOError:
        print("\n✗ Error saving contacts to file.\n")


# ==================== INPUT VALIDATION ====================

def get_non_empty_input(prompt):
    """Get non-empty input from user."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("⚠ Input cannot be empty. Please try again.")


def get_valid_phone():
    """Validate phone number (digits, spaces, hyphens, +)."""
    while True:
        phone = input("Input Phone Number: ").strip()
        if phone and all(c.isdigit() or c in " -+()" for c in phone):
            return phone
        print("⚠ Invalid phone number. Use digits, spaces, hyphens, or +.")


def get_valid_email():
    """Validate email format."""
    while True:
        email = input("Input Email Address: ").strip()
        # Simple email validation
        if re.match(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", email):
            return email
        print("⚠ Invalid email format. Please use a valid email (e.g., user@example.com).")


# ==================== CONTACT OPERATIONS ====================

def save_contact():
    """Save a new contact to the list."""
    print("\n--- Add New Contact ---")
    first_name = get_non_empty_input("Input First Name: ")
    last_name = get_non_empty_input("Input Last Name: ")
    mobile_number = get_valid_phone()
    home_address = get_non_empty_input("Input Residential Address: ")
    email_address = get_valid_email()

    new_contact = {
        "First Name": first_name,
        "Last Name": last_name,
        "Phone Number": mobile_number,
        "Address": home_address,
        "Email": email_address
    }

    contact_list.append(new_contact)
    save_to_file()
    print("\n✓ New contact saved successfully!\n")


def display_contacts():
    """Display all saved contacts."""
    if len(contact_list) == 0:
        print("\n⚠ Contact list is empty.\n")
    else:
        print("\n======= SAVED CONTACTS =======")
        for number, contact in enumerate(contact_list, start=1):
            print(f"\nRecord {number}")
            print(f"  First Name: {contact['First Name']}")
            print(f"  Last Name: {contact['Last Name']}")
            print(f"  Phone Number: {contact['Phone Number']}")
            print(f"  Address: {contact['Address']}")
            print(f"  Email Address: {contact['Email']}")
        print("\n" + "="*30)
        input("\nPress Enter to return to menu...")


def find_contact():
    """Find and display a contact by first name."""
    name_search = input("\nEnter First Name to search: ").strip()
    matches = [c for c in contact_list if c["First Name"].lower() == name_search.lower()]

    if not matches:
        print("\n✗ No matching contact found.\n")
        return

    print("\n--- Contact Details ---")
    for i, contact in enumerate(matches, 1):
        if len(matches) > 1:
            print(f"\nMatch {i}:")
        print(f"First Name: {contact['First Name']}")
        print(f"Last Name: {contact['Last Name']}")
        print(f"Phone Number: {contact['Phone Number']}")
        print(f"Address: {contact['Address']}")
        print(f"Email Address: {contact['Email']}")
    print()


def update_contact():
    """Update an existing contact."""
    remove_name = input("\nEnter First Name to update: ").strip()

    contact_found = False
    for contact in contact_list:
        if contact["First Name"].lower() == remove_name.lower():
            print("\n--- Update Contact ---")
            contact["Phone Number"] = get_valid_phone()
            contact["Email"] = get_valid_email()
            contact["Address"] = get_non_empty_input("Input Residential Address: ")
            
            save_to_file()
            print("\n✓ Contact updated successfully.\n")
            contact_found = True
            break

    if not contact_found:
        print("\n✗ Contact does not exist.\n")


def remove_contact():
    """Remove a contact from the list."""
    remove_name = input("\nEnter First Name to remove: ").strip()

    for contact in contact_list:
        if contact["First Name"].lower() == remove_name.lower():
            contact_list.remove(contact)
            save_to_file()
            print("\n✓ Contact removed successfully.\n")
            return

    print("\n✗ Contact does not exist.\n")


# ==================== MAIN PROGRAM ====================

def main():
    """Main program loop."""
    load_from_file()
    
    while True:
        print("======= CONTACT MANAGEMENT SYSTEM =======")
        print("1. Save Contact")
        print("2. Display Contacts")
        print("3. Find Contact")
        print("4. Update Contact")
        print("5. Remove Contact")
        print("6. Quit Program")
        print("="*40)

        option = input("Select an option (1-6): ").strip()

        if option == "1":
            save_contact()
        elif option == "2":
            display_contacts()
        elif option == "3":
            find_contact()
        elif option == "4":
            update_contact()
        elif option == "5":
            remove_contact()
        elif option == "6":
            print("\n✓ Program closed successfully. Goodbye!\n")
            break
        else:
            print("\n⚠ Invalid selection. Please enter a number between 1-6.\n")


if __name__ == "__main__":
    main()
