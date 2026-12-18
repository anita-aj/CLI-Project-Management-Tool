
import argparse
import sys

from models.project import Project
from models.task import Task
from models.user import User
from utils.display import show_error, show_projects, show_tasks, show_users
from utils.helpers import find_project, find_task, find_user
from utils.storage import load_users, save_users

def add_user(args, users):
    """Create a new user and save it."""
    if find_user(users, args.name):
        raise ValueError(f"User '{args.name}' already exists.")
    user = User(args.name, args.email)
    users.append(user)
    save_users(users)
    print(f"Created user {user}")


def list_users(args, users):
    """Show every user in a table."""
    if not users:
        print("No users yet.")
        return
    show_users(users)



def add_project(args, users):
    """Create a project and attach it to a user"""
    user = find_user(users, args.user)
    if user is None:
        raise ValueError(f"User '{args.user}' not found")
    if find_project(users, args.title):
        raise ValueError(f"A project called '{args.title}' already exists")
    project = Project(args.title, args.description, args.due_date)
    user.add_project(project)
    save_users(users)
    print(f"Added project {project} to {user.name}")

def list_projects(args, users):
    """Print projects, optionally only those owned by one user"""
    if args.user:
        owner = find_user(users, args.user)
        if owner is None:
            raise ValueError(f"User '{args.user}' not found.")
        users = [owner]
    rows = [(user, project) for user in users for project in user.projects]
    if not rows:
        print("No projects found.")
        return
    show_projects(rows)


def add_task(args, users):
    """Add a task to a project, optionally assigned to a user."""
    project = find_project(users, args.project)
    if project is None:
        raise ValueError(f"Project '{args.project}' not found.")
    assignee = ""
    if args.assigned_to:
        user = find_user(users, args.assigned_to)
        if user is None:
            raise ValueError(f"User '{args.assigned_to}' not found.")
        assignee = user.name
    task = Task(args.title, assigned_to=assignee)
    project.add_task(task)
    save_users(users)
    print(f"Added task {task}")


def list_tasks(args, users):
    """Show the tasks of one project in a table."""
    project = find_project(users, args.project)
    if project is None:
        raise ValueError(f"Project '{args.project}' not found.")
    if not project.tasks:
        print("No tasks yet.")
        return
    show_tasks(project)
    

def complete_task(args, users):
    """Mark a task as done."""
    task = find_task(users, args.task_id)
    if task is None:
        raise ValueError(f"Task #{args.task_id} not found.")
    task.complete()
    save_users(users)
    print(f"Completed {task}")


def update_project(args, users):
    """Change the title, description or due date of a project."""
    project = find_project(users, args.title)
    if project is None:
        raise ValueError(f"Project '{args.title}' not found.")
    if args.new_title:
        if find_project(users, args.new_title):
            raise ValueError(f"A project called '{args.new_title}' already exists.")
        project.title = args.new_title
    if args.description is not None:
        project.description = args.description
    if args.due_date is not None:
        project.due_date = args.due_date
    save_users(users)
    print(f"Updated project {project}")


def search_projects(args, users):
    """Print projects whose title or description contains a keyword"""
    keyword = args.keyword.lower()
    rows = [
        (user, project)
        for user in users
        for project in user.projects
        if keyword in project.title.lower() or keyword in project.description.lower()
    ]
    if not rows:
        print(f"No projects match '{args.keyword}'.")
        return
    show_projects(rows)




def add_project(args, users):
    """Create a project and attach it to a user"""
    user = find_user(users, args.user)
    if user is None:
        raise ValueError(f"User '{args.user}' not found")
    if find_project(users, args.title):
        raise ValueError(f"A project called '{args.title}' already exists")
    project = Project(args.title, args.description, args.due_date)
    user.add_project(project)
    save_users(users)
    print(f"Added project {project} to {user.name}")

def list_projects(args, users):
    """Print projects, optionally only those owned by one user"""
    if args.user:
        owner = find_user(users, args.user)
        if owner is None:
            raise ValueError(f"User '{args.user}' not found.")
        users = [owner]
    rows = [(user, project) for user in users for project in user.projects]
    if not rows:
        print("No projects found.")
    for user, project in rows:
        print(f"{user.name}: {project}")


def add_task(args, users):
    """Add a task to a project, optionally assigned to a user."""
    project = find_project(users, args.project)
    if project is None:
        raise ValueError(f"Project '{args.project}' not found.")
    assignee = ""
    if args.assigned_to:
        user = find_user(users, args.assigned_to)
        if user is None:
            raise ValueError(f"User '{args.assigned_to}' not found.")
        assignee = user.name
    task = Task(args.title, assigned_to=assignee)
    project.add_task(task)
    save_users(users)
    print(f"Added task {task}")


def list_tasks(args, users):
    """Print the tasks of one project."""
    project = find_project(users, args.project)
    if project is None:
        raise ValueError(f"Project '{args.project}' not found.")
    if not project.tasks:
        print("No tasks yet.")
    for task in project.tasks:
        suffix = f" (assigned to {task.assigned_to})" if task.assigned_to else ""
        print(f"{task}{suffix}")


def complete_task(args, users):
    """Mark a task as done."""
    task = find_task(users, args.task_id)
    if task is None:
        raise ValueError(f"Task #{args.task_id} not found.")
    task.complete()
    save_users(users)
    print(f"Completed {task}")


def update_project(args, users):
    """Change the title, description or due date of a project."""
    project = find_project(users, args.title)
    if project is None:
        raise ValueError(f"Project '{args.title}' not found.")
    if args.new_title:
        if find_project(users, args.new_title):
            raise ValueError(f"A project called '{args.new_title}' already exists.")
        project.title = args.new_title
    if args.description is not None:
        project.description = args.description
    if args.due_date is not None:
        project.due_date = args.due_date
    save_users(users)
    print(f"Updated project {project}")


def search_projects(args, users):
    """Print projects whose title or description contains a keyword"""
    keyword = args.keyword.lower()
    rows = [
        (user, project)
        for user in users
        for project in user.projects
        if keyword in project.title.lower() or keyword in project.description.lower()
    ]
    if not rows:
        print(f"No projects match '{args.keyword}'.")
    for user, project in rows:
        print(f"{user.name}: {project}")


def build_parser():
    """Create the argparse parser that defines every command."""
    parser = argparse.ArgumentParser(description="Project Management CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)
    parser_add_user = subparsers.add_parser("add-user", help="Create a new user")
    parser_add_user.add_argument("--name", required=True, help="Full name of the user")
    parser_add_user.add_argument("--email", default="", help="Email address of the user")
    parser_add_user.set_defaults(handler=add_user)
    parser_list_users = subparsers.add_parser("list-users", help="Show all users")
    parser_list_users.set_defaults(handler=list_users)
    parser_add_project = subparsers.add_parser("add-project", help="Add a project to a user")
    parser_add_project.add_argument("--user", required=True, help="Name of the project owner")
    parser_add_project.add_argument("--title", required=True, help="Project title")
    parser_add_project.add_argument("--description", default="", help="Short description")
    parser_add_project.add_argument("--due-date", default="", help="Due date as YYYY-MM-DD")
    parser_add_project.set_defaults(handler=add_project)
    parser_list_projects = subparsers.add_parser("list-projects", help="Show projects")
    parser_list_projects.add_argument("--user", default="", help="Only show this user's projects")
    parser_list_projects.set_defaults(handler=list_projects)
    parser_add_task = subparsers.add_parser("add-task", help="Add a task to a project")
    parser_add_task.add_argument("--project", required=True, help="Title of the project")
    parser_add_task.add_argument("--title", required=True, help="Task title")
    parser_add_task.add_argument("--assigned-to", default="", help="Name of the user responsible")
    parser_add_task.set_defaults(handler=add_task)
    parser_list_tasks = subparsers.add_parser("list-tasks", help="Show a project's tasks")
    parser_list_tasks.add_argument("--project", required=True, help="Title of the project")
    parser_list_tasks.set_defaults(handler=list_tasks)
    parser_complete_task = subparsers.add_parser("complete-task", help="Mark a task as done")
    parser_complete_task.add_argument("--task-id", type=int, required=True, help="ID of the task")
    parser_complete_task.set_defaults(handler=complete_task)
    parser_update_project = subparsers.add_parser("update-project", help="Edit a project")
    parser_update_project.add_argument("--title", required=True, help="Current project title")
    parser_update_project.add_argument("--new-title", help="New title")
    parser_update_project.add_argument("--description", help="New description")
    parser_update_project.add_argument("--due-date", help="New due date (YYYY-MM-DD)")
    parser_update_project.set_defaults(handler=update_project)
    parser_search = subparsers.add_parser("search-projects", help="Search projects by keyword")
    parser_search.add_argument("--keyword", required=True, help="Text to look for")
    parser_search.set_defaults(handler=search_projects)
    return parser


def main(argv=None):
    """Parse the command line, run the chosen command, return an exit code"""
    parser = build_parser()
    args = parser.parse_args(argv)
    users = load_users()
    try:
        args.handler(args, users)
    except ValueError as error:
        show_error(error)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())