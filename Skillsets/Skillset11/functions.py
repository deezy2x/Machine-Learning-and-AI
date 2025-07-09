import re

def is_valid_email(email):
    """Check if the email is valid using regex."""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

def is_valid_phone(phone):
    """Check if the phone number is valid (digits, dashes, parentheses)."""
    pattern = r'^\(?\d{3}\)?[-\s]?\d{3}[-\s]?\d{4}$'
    return re.match(pattern, phone) is not None

def get_emails(count=4):
    """Prompt user to enter a set number of valid emails."""
    emails = []
    print(f"Enter {count} valid email addresses:")
    while len(emails) < count:
        email = input(f"Email {len(emails)+1}: ").strip()
        if is_valid_email(email):
            emails.append(email)
        else:
            print("Invalid email format. Please try again.")
    return emails

def get_phones(emails):
    """Prompt user for phone numbers corresponding to each email."""
    contact_list = {}
    print("\nNow enter phone numbers for each email:")
    for email in emails:
        while True:
            phone = input(f"Phone number for {email}: ").strip()
            if is_valid_phone(phone):
                contact_list[email] = phone
                break
            else:
                print("Invalid phone number format. Please use formats like 1234567890 or 123-456-7890.")
    return contact_list

def display_contacts(contact_list):
    """Print all stored contacts and dictionary details."""
    print("\nAll Contacts:")
    for email, phone in contact_list.items():
        print(f"Email: {email}, Phone: {phone}")

    print("\nEntire Dictionary:")
    print(contact_list)

    print("\nKeys:")
    for key in contact_list.keys():
        print(key)

    print("\nValues:")
    for value in contact_list.values():
        print(value)

    print("\nItems:")
    for item in contact_list.items():
        print(item)
