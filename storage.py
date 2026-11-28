import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "emails.json"


def load_emails():
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_emails(emails):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(emails, file, indent=4)
