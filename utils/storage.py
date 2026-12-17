import json
from pathlib import Path
from models.user import User

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "data.json"


def save_users(users, path=None):
    """Write all users with their projects and tasks to a JSON file."""
    path = path or DATA_FILE
    path.parent.mkdir(exist_ok=True)
    with open(path, "w") as file:
        json.dump([user.to_dict() for user in users], file, indent=2)

def load_users(path=None):
    """Read users from the JSON file and rebuild the objects."""
    path = path or DATA_FILE
    with open(path) as file:
        data = json.load(file)
    return [User.from_dict(item) for item in data]