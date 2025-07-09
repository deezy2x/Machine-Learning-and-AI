from functions import get_emails, get_phones, display_contacts
print("Developer:Dorien Fertil")
print("Working with list, dictionaries, and user entered values")
print("Program Requirements")
print("1. Write a program the prints all elements of a user entered list")
print("2. Must preform data validation")
print("3. Disctionary key must be users e-mail address")
def main():
    emails = get_emails()
    contacts = get_phones(emails)
    display_contacts(contacts)

if __name__ == "__main__":
    main()
