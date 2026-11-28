from email_manager import EmailManager

manager = EmailManager()


def get_email_id():
    try:
        return int(input("Enter Email ID: "))
    except ValueError:
        print("Please enter a valid numeric ID.")
        return None


def add_email():
    print("\n========== ADD EMAIL ==========")

    sender = input("Sender email: ").strip()
    subject = input("Subject: ").strip()
    message = input("Message: ").strip()

    if not sender or not subject or not message:
        print("\nAll fields are required.")
        return

    print("\nAvailable Categories:")

    for index, category in enumerate(manager.CATEGORIES, start=1):
        print(f"{index}. {category}")

    try:
        choice = int(input("Select category: "))

        if not 1 <= choice <= len(manager.CATEGORIES):
            print("Invalid category.")
            return

        category = manager.CATEGORIES[choice - 1]

        manager.add_email(sender, subject, message, category)

    except ValueError:
        print("Please enter a valid number.")


def update_category():
    email_id = get_email_id()

    if email_id is None:
        return

    print("\nAvailable Categories:")

    for index, category in enumerate(manager.CATEGORIES, start=1):
        print(f"{index}. {category}")

    try:
        choice = int(input("Select new category: "))

        if 1 <= choice <= len(manager.CATEGORIES):
            category = manager.CATEGORIES[choice - 1]
            manager.update_category(email_id, category)
        else:
            print("Invalid category.")

    except ValueError:
        print("Please enter a valid number.")


def search_emails():
    keyword = input("Enter search keyword: ").strip()

    if keyword:
        manager.search_emails(keyword)
    else:
        print("Search keyword cannot be empty.")


def filter_category():
    print("\nAvailable Categories:")

    for index, category in enumerate(manager.CATEGORIES, start=1):
        print(f"{index}. {category}")

    try:
        choice = int(input("Select category: "))

        if 1 <= choice <= len(manager.CATEGORIES):
            manager.filter_category(manager.CATEGORIES[choice - 1])
        else:
            print("Invalid category.")

    except ValueError:
        print("Please enter a valid number.")


def main():
    while True:
        print("\n" + "=" * 45)
        print("         PERSONAL EMAIL ORGANIZER")
        print("=" * 45)

        print("1. Add Email")
        print("2. View All Emails")
        print("3. Search Emails")
        print("4. Filter by Category")
        print("5. View Read Emails")
        print("6. View Unread Emails")
        print("7. Mark Email as Read")
        print("8. Mark Email as Unread")
        print("9. Update Email Category")
        print("10. Delete Email")
        print("11. Inbox Statistics")
        print("12. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_email()

        elif choice == "2":
            manager.view_emails()

        elif choice == "3":
            search_emails()

        elif choice == "4":
            filter_category()

        elif choice == "5":
            manager.filter_status("Read")

        elif choice == "6":
            manager.filter_status("Unread")

        elif choice == "7":
            email_id = get_email_id()

            if email_id is not None:
                manager.mark_as_read(email_id)

        elif choice == "8":
            email_id = get_email_id()

            if email_id is not None:
                manager.mark_as_unread(email_id)

        elif choice == "9":
            update_category()

        elif choice == "10":
            email_id = get_email_id()

            if email_id is not None:
                confirmation = input(
                    "Delete this email record? (yes/no): "
                ).strip().lower()

                if confirmation == "yes":
                    manager.delete_email(email_id)
                else:
                    print("Deletion cancelled.")

        elif choice == "11":
            manager.show_statistics()

        elif choice == "12":
            print("\nThank you for using Personal Email Organizer!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
