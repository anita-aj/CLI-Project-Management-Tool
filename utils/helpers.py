def find_user(users, name):
    """Return the user with this name or none."""
    for user in users:
        if user.name.lower() == name.strip().lower():
            return user
    return None


def find_project(users, title):
    """Return the project with this title or none."""
    for user in users:
        for project in user.projects:
            if project.title.lower() == title.strip().lower():
                return project
    return None


def find_task(users, task_id):
    """Return the task with this ID or none."""
    for user in users:
        for project in user.projects:
            for task in project.tasks:
                if task.id == task_id:
                    return task
    return None