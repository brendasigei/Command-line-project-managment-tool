"""CLI entry point for the project tracker."""

import argparse
import logging
import sys
from pathlib import Path

from models import Task
from utils import commands
from utils.storage import StorageError, load_data, save_data

DATA_FILE = Path(__file__).parent / "data" / "database.json"
logger = logging.getLogger(__name__)


def build_parser():
    """Define all subcommands and their options."""
    parser = argparse.ArgumentParser(description="Project management CLI")
    parser.add_argument("--debug", action="store_true", help="show debug logs")
    subparsers = parser.add_subparsers(dest="command", required=True)

    def command(name, func, help_text, required=(), optional=(), saves=True):
        sub = subparsers.add_parser(name, help=help_text)
        for option in required:
            sub.add_argument(f"--{option}", required=True)
        for option, default in optional:
            sub.add_argument(f"--{option}", default=default)
        sub.set_defaults(func=func, saves=saves)
        return sub

    command("add-user", commands.add_user, "add a user",
            ["name"], [("email", "")])
    command("list-users", commands.list_users, "list users", saves=False)
    command("update-user", commands.update_user, "update a user",
            ["name"], [("new-name", None), ("email", None)])

    command("add-project", commands.add_project, "add a project",
            ["user", "title"], [("description", ""), ("due-date", "")])
    command("list-projects", commands.list_projects, "list or search projects",
            optional=[("user", None), ("search", None)], saves=False)
    command("update-project", commands.update_project, "update a project",
            ["title"], [("new-title", None), ("description", None),
                        ("due-date", None)])

    command("add-task", commands.add_task, "add a task",
            ["project", "title"], [("assigned-to", None)])
    command("list-tasks", commands.list_tasks, "list tasks", ["project"], saves=False)
    update = command("update-task", commands.update_task, "update a task",
                     ["project", "title"], [("new-title", None)])
    update.add_argument("--status", choices=Task.STATUSES)
    command("assign-task", commands.assign_task, "add a contributor",
            ["project", "title", "user"])
    command("complete-task", commands.complete_task, "complete a task",
            ["project", "title"])
    return parser


def main(argv=None, data_file=DATA_FILE):
    """Run one command and return an exit code."""
    args = build_parser().parse_args(argv)
    logging.basicConfig(format="%(levelname)s: %(message)s")
    logging.getLogger().setLevel(logging.DEBUG if args.debug else logging.WARNING)
    logger.debug("Arguments: %s", vars(args))

    try:
        load_data(data_file)
        args.func(args)
        if args.saves:
            save_data(data_file)
    except (ValueError, StorageError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
