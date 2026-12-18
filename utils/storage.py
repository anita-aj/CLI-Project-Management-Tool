import json
from pathlib import Path
from models.user import User

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "data.json"


def save_users(users, path=None):
    """Write all users with their projects and tasks to a JSON file."""
    path = path or DATA_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as file:
        json.dump([user.to_dict() for user in users], file, indent=2)

def load_users(path=None):
    """Read users from the JSON file, coping with missing or bad data"""
    path = path or DATA_FILE
    try:
        with open(path) as file:
            data = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Warning: the data file is not valid JSON. Starting with no data.")
        return []

    try:
        return [User.from_dict(item) for item in data]
    except (KeyError, TypeError, ValueError):
        print("Warning: the data file has the wrong structure. Starting with no data.")
        return []