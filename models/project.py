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

    def add_task(self, task):
        """Attach a task to this project (one to many)"""
        self.tasks.append(task)