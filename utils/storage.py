import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "data.json"


def save_users(users, path=None):
    """Write all users with their projects and tasks to a JSON file."""
    path = path or DATA_FILE
    path.parent.mkdir(exist_ok=True)
    with open(path, "w") as file:
        json.dump([user.to_dict() for user in users], file, indent=2)