from datetime import datetime
from storage import load_emails, save_emails


class EmailManager:

    CATEGORIES = [
        "Work",
        "Personal",
        "Education",
        "Important",
        "Other"
    ]

    def __init__(self):
        self.emails = load_emails()

    def generate_id(self):
        if not self.emails:
            return 1

        return max(email["id"] for email in self.emails) + 1

    def add_email(self, sender, subject, message, category):
        email = {
            "id": self.generate_id(),
            "sender": sender,
            "subject": subject,
            "message": message,
            "category": category,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "status": "Unread"
        }

        self.emails.append(email)
        save_emails(self.emails)

        print("\nEmail record added successfully!")

    def view_emails(self, records=None):
        if records is None:
            records = self.emails

        if not records:
            print("\nNo email records found.")
            return

        for email in records:
            print("\n" + "=" * 45)
            print(f"ID       : {email['id']}")
            print(f"Sender   : {email['sender']}")
            print(f"Subject  : {email['subject']}")
            print(f"Message  : {email['message']}")
            print(f"Category : {email['category']}")
            print(f"Date     : {email['date']}")
            print(f"Status   : {email['status']}")

    def find_email(self, email_id):
        for email in self.emails:
            if email["id"] == email_id:
                return email

        return None

    def search_emails(self, keyword):
        keyword = keyword.lower()

        results = [
            email for email in self.emails
            if keyword in email["sender"].lower()
            or keyword in email["subject"].lower()
            or keyword in email["message"].lower()
        ]

        self.view_emails(results)

    def filter_category(self, category):
        results = [
            email for email in self.emails
            if email["category"].lower() == category.lower()
        ]

        self.view_emails(results)

    def filter_status(self, status):
        results = [
            email for email in self.emails
            if email["status"].lower() == status.lower()
        ]

        self.view_emails(results)

    def mark_as_read(self, email_id):
        email = self.find_email(email_id)

        if not email:
            print("\nEmail record not found.")
            return

        email["status"] = "Read"
        save_emails(self.emails)

        print("\nEmail marked as read.")

    def mark_as_unread(self, email_id):
        email = self.find_email(email_id)

        if not email:
            print("\nEmail record not found.")
            return

        email["status"] = "Unread"
        save_emails(self.emails)

        print("\nEmail marked as unread.")

    def update_category(self, email_id, category):
        email = self.find_email(email_id)

        if not email:
            print("\nEmail record not found.")
            return

        if category not in self.CATEGORIES:
            print("\nInvalid category.")
            return

        email["category"] = category
        save_emails(self.emails)

        print("\nEmail category updated.")

    def delete_email(self, email_id):
        email = self.find_email(email_id)

        if not email:
            print("\nEmail record not found.")
            return

        self.emails.remove(email)
        save_emails(self.emails)

        print("\nEmail deleted successfully.")

    def show_statistics(self):
        total = len(self.emails)

        if total == 0:
            print("\nNo email records available.")
            return

        read = sum(1 for email in self.emails if email["status"] == "Read")
        unread = total - read

        print("\n========== INBOX STATISTICS ==========")
        print(f"Total Emails : {total}")
        print(f"Read Emails  : {read}")
        print(f"Unread Emails: {unread}")

        print("\nCategory-wise Count:")

        for category in self.CATEGORIES:
            count = sum(
                1 for email in self.emails
                if email["category"] == category
            )

            print(f"{category}: {count}")
