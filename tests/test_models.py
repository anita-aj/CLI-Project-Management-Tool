import pytest

from models.project import Project
from models.task import Task
from models.user import User


def test_user_can_hold_projects():
    user = User("Anita", "anita@example.com")
    project = Project("CLI Tool")
    user.add_project(project)
    assert project in user.projects


def test_empty_name_is_rejected():
    with pytest.raises(ValueError):
        User("   ")


def test_bad_email_is_rejected():
    with pytest.raises(ValueError):
        User("Anita", "not-an-email")


def test_invalid_task_status_is_rejected():
    with pytest.raises(ValueError):
        Task("Write code", status="finished")


def test_complete_marks_task_done():
    task = Task("Write code")
    task.complete()
    assert task.status == "done"


def test_bad_due_date_is_rejected():
    with pytest.raises(ValueError):
        Project("CLI Tool", due_date="31/12/2026")


def test_ids_increase():
    first = Task("One")
    second = Task("Two")
    assert second.id == first.id + 1


def test_round_trip_through_dict():
    user = User("Anita", "anita@example.com")
    project = Project("CLI Tool", "demo", "2026-12-31")
    project.add_task(Task("Write code", assigned_to="Anita"))
    user.add_project(project)

    copy = User.from_dict(user.to_dict())

    assert copy.name == "Anita"
    assert copy.projects[0].title == "CLI Tool"
    assert copy.projects[0].tasks[0].assigned_to == "Anita"