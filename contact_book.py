import csv
import os

FILENAME = "contacts.csv"

#1. Create CSV file
if not os.path.exists(FILENAME):
    with open(FILENAME, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Phone", "Email"])


#2. Add a new contact
def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone: ")
    email = input("Enter Email: ")
    with open(FILENAME, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([name, phone, email])
    print("Contact added successfully!\n")


#3. Display all contacts
def display_contacts():
    with open(FILENAME, 'r') as file:
        reader = csv.reader(file)
        data = list(reader)
        if len(data) <= 1:
            print("No contacts found.\n")
        else:
            #header
            header = data[0]
            print(f"{header[0]:<20}{header[1]:<20}{header[2]:<30}")
            print("-" * 70)
            #rows
            for row in data[1:]:
                print(f"{row[0]:<20}{row[1]:<20}{row[2]:<30}")
            print()


#4. Search contact by name
def search_contact():
    name_to_search = input("Enter the name to search: ").lower()
    found = []
    with open(FILENAME, 'r') as file:
        reader = csv.reader(file)
        header = next(reader)
        for row in reader:
            if name_to_search in row[0].lower():
                found.append(row)

    if found:
        print(f"{header[0]:<20}{header[1]:<20}{header[2]:<30}")
        print("-" * 70)
        for row in found:
            print(f"{row[0]:<20}{row[1]:<20}{row[2]:<30}")
        print()
    else:
        print("No contact found with that name.\n")


#5. Menu
def main():
    while True:
        print("\n Mini Contact Book")
        print("1. Add Contact")
        print("2. Display Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Enter choice: ")
        if choice == '1':
            add_contact()
        elif choice == '2':
            display_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice! Try again.\n")


if __name__ == "__main__":
    main()
