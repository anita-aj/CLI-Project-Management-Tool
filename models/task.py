class Task:
    """A single piece of work that belongs to a project"""

    _next_id = 1

    VALID_STATUSES = ("pending", "done")

    def __init__(self, title, status="pending", assigned_to="", task_id=None):
        if task_id is None:
            task_id = Task._next_id
        Task._next_id = max(Task._next_id, task_id + 1)
        self.id = task_id
        self.title = title
        self.status = status
        self.assigned_to = assigned_to

    @property
    def status(self):
        """The task status: 'pending' or 'done'"""
        return self._status

    @status.setter
    def status(self, value):
        if value not in Task.VALID_STATUSES:
            raise ValueError(f"Status must be one of {Task.VALID_STATUSES}.")
        self._status = value

    def complete(self):
        """Mark this task as finished."""
        self.status = "done"

    def to_dict(self):
        """Convert this task to a plain dictionary for JSON"""
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to,
        }

    @classmethod
    def from_dict(cls, data):
        """Build a Task from a dictionary loaded from JSON."""
        return cls(data["title"], data["status"], data.get("assigned_to", ""), data["id"])

    def __str__(self):
        mark = "x" if self.status == "done" else " "
        return f"[{mark}] #{self.id} {self.title}"

    def __repr__(self):
        return f"Task(id={self.id}, title={self.title!r}, status={self.status!r})"