from models.project import Project
from models.user import User
from utils import storage


def test_save_then_load(tmp_path):
    path = tmp_path / "data.json"
    user = User("Anita", "anita@example.com")
    user.add_project(Project("CLI Tool"))

    storage.save_users([user], path)
    loaded = storage.load_users(path)

    assert loaded[0].name == "Anita"
    assert loaded[0].projects[0].title == "CLI Tool"


def test_save_creates_missing_parent_directories(tmp_path):
    path = tmp_path / "nested" / "directory" / "data.json"

    storage.save_users([], path)

    assert path.exists()
    assert storage.load_users(path) == []


def test_missing_file_gives_empty_list(tmp_path):
    assert storage.load_users(tmp_path / "nope.json") == []


def test_corrupted_file_gives_empty_list(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("this is not json")
    assert storage.load_users(path) == []
