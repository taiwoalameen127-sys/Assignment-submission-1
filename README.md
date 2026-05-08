# Contact Management System

A Python-based contact management application with persistent data storage.

## Features

✓ **Save Contacts** - Add new contacts with full information  
✓ **Display Contacts** - View all saved contacts  
✓ **Find Contacts** - Search contacts by first name  
✓ **Update Contacts** - Modify existing contact information  
✓ **Remove Contacts** - Delete contacts from the system  
✓ **Data Persistence** - Contacts saved to JSON file  
✓ **Input Validation** - Phone number and email format validation  

## Installation

1. Clone the repository:
```bash
git clone https://github.com/taiwoalameen127-sys/Assignment-submission-1.git
cd Assignment-submission-1
```

2. Run the program:
```bash
python contact_management_system.py
```

## Usage

The program presents a menu-driven interface:

```
======= CONTACT MANAGEMENT SYSTEM =======
1. Save Contact
2. Display Contacts
3. Find Contact
4. Update Contact
5. Remove Contact
6. Quit Program
```

### Adding a Contact
- Select option 1
- Enter: First Name, Last Name, Phone Number, Address, Email
- Contact is automatically saved to `contacts.json`

### Viewing Contacts
- Select option 2 to see all saved contacts

### Finding a Contact
- Select option 3
- Enter the first name to search
- View contact details

### Updating a Contact
- Select option 4
- Enter the first name of the contact to update
- Update phone, email, and address

### Removing a Contact
- Select option 5
- Enter the first name of the contact to remove

## Data Storage

Contacts are stored in `contacts.json` in the following format:

```json
[
  {
    "First Name": "John",
    "Last Name": "Doe",
    "Phone Number": "123-456-7890",
    "Address": "123 Main St",
    "Email": "john@example.com"
  }
]
```

## Validation

- **Phone Numbers**: Accepts digits, spaces, hyphens, parentheses, and + symbol
- **Email Addresses**: Validates standard email format
- **Empty Fields**: All fields must contain data

## Author

Taiwo Alameen
