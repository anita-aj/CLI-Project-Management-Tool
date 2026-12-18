import pytest

from main import main
from utils import storage


@pytest.fixture(autouse=True)
def temp_data_file(tmp_path, monkeypatch):
    """Send all saved data to a temporary file during every test."""
    monkeypatch.setattr(storage, "DATA_FILE", tmp_path / "data.json")


def test_add_user_saves_to_file():
    assert main(["add-user", "--name", "Anita"]) == 0
    assert storage.load_users()[0].name == "Anita"


def test_duplicate_user_fails():
    main(["add-user", "--name", "Anita"])
    assert main(["add-user", "--name", "Anita"]) == 1


def test_add_project_for_unknown_user_fails():
    assert main(["add-project", "--user", "Ghost", "--title", "X"]) == 1


def test_list_users_prints_names(capsys):
    main(["add-user", "--name", "Anita"])
    main(["list-users"])
    assert "Anita" in capsys.readouterr().out


def test_list_projects_prints_rich_table(capsys):
    main(["add-user", "--name", "Anita"])
    main(["add-project", "--user", "Anita", "--title", "CLI Tool"])
    capsys.readouterr()

    assert main(["list-projects"]) == 0

    output = capsys.readouterr().out
    assert "Title" in output
    assert "CLI Tool" in output


def test_full_flow_completes_a_task():
    main(["add-user", "--name", "Anita"])
    main(["add-project", "--user", "Anita ", "--title", "CLI Tool"])
    main(["add-task", "--project", "CLI Tool", "--title", "Write code"])
    task_id = storage.load_users()[0].projects[0].tasks[0].id

    assert main(["complete-task", "--task-id", str(task_id)]) == 0
    assert storage.load_users()[0].projects[0].tasks[0].status == "done"