import json
import os

def load_members(file_path):
    """Load members from a JSON file."""
    if os.path.exists(file_path):
        with open(file_path, 'r') as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []  # Return an empty list if the file is empty or corrupted
    return []  # Return an empty list if the file doesn't exist

def save_members(file_path, members):
    """Save members to a JSON file."""
    with open(file_path, 'w') as file:
        json.dump(members, file, indent=4)

def append_member(file_path, member):
    """Append a new member to the existing file."""
    members = load_members(file_path)
    members.append(member)
    save_members(file_path, members)

def register_member(file_path):
    """Register a new member."""
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    member = {"name": name, "email": email}
    append_member(file_path, member)
    print(f"{name} has been registered successfully!")

def view_members(file_path):
    """Display all registered members."""
    members = load_members(file_path)
    if members:
        print("\nRegistered Members:")
        for member in members:
            print(f"Name: {member['name']}, Email: {member['email']}")
    else:
        print("No members registered yet.")

def main():
    file_path = 'members.json'

    while True:
        print("\nWelcome to the 4K Club Registration!")
        print("1. Register a new member")
        print("2. View registered members")
        print("3. Save and exit")
        choice = input("Choose an option (1-3): ")

        if choice == '1':
            register_member(file_path)
        elif choice == '2':
            view_members(file_path)
        elif choice == '3':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
