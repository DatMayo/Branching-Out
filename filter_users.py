import json


def load_users():
    """Load users from JSON file."""
    with open("users.json", "r") as file:
        return json.load(file)


def filter_users_by_name(name):
    """Filter users by name (case-insensitive)."""
    users = load_users()
    filtered_users = [
        user for user in users 
        if user["name"].lower() == name.lower()
    ]
    
    for user in filtered_users:
        print(user)


def filter_users_by_age(age):
    """Filter users by exact age match."""
    users = load_users()
    filtered_users = [user for user in users if user["age"] == age]
    
    for user in filtered_users:
        print(user)


def filter_users_by_email(email):
    """Filter users by email (case-insensitive)."""
    users = load_users()
    filtered_users = [
        user for user in users 
        if user["email"].lower() == email.lower()
    ]
    
    for user in filtered_users:
        print(user)


def main():
    """Main function to handle user input and filter selection."""
    filter_option = input(
        "What would you like to filter by? (name/age/email): "
    ).strip().lower()

    if filter_option == "name":
        name_to_search = input("Enter a name to filter users: ").strip()
        filter_users_by_name(name_to_search)
    elif filter_option == "age":
        try:
            age_to_search = int(input("Enter an age to filter users: ").strip())
            filter_users_by_age(age_to_search)
        except ValueError:
            print("Please enter a valid age (number).")
    elif filter_option == "email":
        email_to_search = input("Enter an email to filter users: ").strip()
        filter_users_by_email(email_to_search)
    else:
        print(f"Filtering by '{filter_option}' is not supported. Please use: name, age, or email.")


if __name__ == "__main__":
    main()
