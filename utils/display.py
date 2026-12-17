from rich.console import Console
from rich.table import Table

console = Console()


def show_users(users):
    """Print users as a table"""
    table = Table(title="Users")
    table.add_column("ID", justify="right")
    table.add_column("Name")
    table.add_column("Email")
    table.add_column("Projects", justify="right")
    for user in users:
        table.add_row(str(user.id), user.name, user.email or "-", str(len(user.projects)))
    console.print(table)


def show_projects(rows):
    """Print user, project pairs as a table"""
    table = Table(title="Projects")
    table.add_column("ID", justify="right")
    table.add_column("Title")
    table.add_column("Owner")
    table.add_column("Due")
    table.add_column("Tasks done", justify="right")
    for user, project in rows:
        done = sum(1 for task in project.tasks if task.status == "done")
        table.add_row(
            str(project.id),
            project.title,
            user.name,
            project.due_date or "-",
            f"{done}/{len(project.tasks)}",
        )
    console.print(table)


def show_tasks(project):
    """Print one project's tasks as a table"""
    table = Table(title=f"Tasks in {project.title}")
    table.add_column("ID", justify="right")
    table.add_column("Title")
    table.add_column("Status")
    table.add_column("Assigned to")
    for task in project.tasks:
        if task.status == "done":
            status = "[green]done[/green]"
        else:
            status = "[yellow]pending[/yellow]"
        table.add_row(str(task.id), task.title, status, task.assigned_to or "-")
    console.print(table)


def show_error(message):
    """Print an error message in red"""
    console.print(f"[red]Error:[/red] {message}")