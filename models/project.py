from datetime import datetime
from models.task import Task

class Project:
    """A project that belongs to a user and holds many tasks"""

    _next_id = 1

    def __init__(self, title, description="", due_date="", project_id=None):
        if project_id is None:
            project_id = Project._next_id
        Project._next_id = max(Project._next_id, project_id + 1)
        self.id = project_id
        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

    @property
    def title(self):
        """The project title (never empty)."""
        return self._title

    @title.setter
    def title(self, value):
        value = value.strip()
        if not value:
            raise ValueError("Project title cannot be empty.")
        self._title = value

    @property
    def due_date(self):
        """The due date as YYYY-MM-DD text, or blank."""
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        if value:
            try:
                datetime.strptime(value, "%Y-%m-%d")
            except ValueError:
                raise ValueError("Due date must look like YYYY-MM-DD.")
        self._due_date = value

    def add_task(self, task):
        """Attach a task to this project (one to many)"""
        self.tasks.append(task)

    def to_dict(self):
        """Convert this project, with its tasks, to a plain dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [task.to_dict() for task in self.tasks],
        }

    @classmethod
    def from_dict(cls, data):
        """Build a Project (and its tasks) from a loaded dictionary."""
        project = cls(
            data["title"],
            data.get("description", ""),
            data.get("due_date", ""),
            data["id"],
        )
        project.tasks = [Task.from_dict(item) for item in data.get("tasks", [])]
        return project

    def __str__(self):
        done = sum(1 for task in self.tasks if task.status == "done")
        due = self.due_date or "no due date"
        return f"#{self.id} {self.title} (due: {due}) - {done}/{len(self.tasks)} tasks done"

    def __repr__(self):
        return f"Project(id={self.id}, title={self.title!r})"