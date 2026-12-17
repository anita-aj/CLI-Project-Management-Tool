import argparse
import sys

from utils.storage import load_users


def build_parser():
    """Create the argparse parser that defines every command."""
    parser = argparse.ArgumentParser(description="Project Management CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)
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