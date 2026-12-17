from models.person import Person


class User(Person):
    """A team member who owns one or more projects."""

    _next_id = 1

    def __init__(self, name, email="", user_id=None):
        super().__init__(name, email)
        if user_id is None:
            user_id = User._next_id
        User._next_id = max(User._next_id, user_id + 1)
        self.id = user_id
        self.projects = []

    def add_project(self, project):
        """Attach a project to this user (one to many)"""
        self.projects.append(project)

    def __str__(self):
        return f"#{self.id} {self.name} ({len(self.projects)} projects)"

    def __repr__(self):
        return f"User(id={self.id}, name={self.name!r})"