class Task:
    """A single piece of work that belongs to a project"""

    _next_id = 1

    def __init__(self, title, status="pending", assigned_to="", task_id=None):
        if task_id is None:
            task_id = Task._next_id
        Task._next_id = max(Task._next_id, task_id + 1)
        self.id = task_id
        self.title = title
        self.status = status
        self.assigned_to = assigned_to

    def complete(self):
        """Mark this task as finished."""
        self.status = "done"