
import argparse
import sys

from models.user import User
from utils.helpers import find_user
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
    """Print every user"""
    if not users:
        print("No users yet")
    for user in users:
        print(user)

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
    return parser


def main(argv=None):
    """Parse the command line, run the chosen command, return an exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)
    users = load_users()
    try:
        args.handler(args, users)
    except ValueError as error:
        print(f"Error: {error}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())