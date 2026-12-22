"""JSON persistence for project-tracker models."""

import json
from pathlib import Path

from models.project import Project
from models.task import Task
from models.user import User


class StorageError(Exception):
    """Raised when persisted data cannot be read or written."""


def _clear_all():
    User.clear()
    Project.clear()
    Task.clear()


def load_data(path):
    """Load the registry from a JSON file, or leave it empty if absent."""
    path = Path(path)
    if not path.exists():
        _clear_all()
        return

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            raise TypeError("top-level JSON value must be an object")

        _clear_all()
        for item in data.get("users", []):
            User.create(item["name"], item.get("email", ""), id=item["id"])
        for item in data.get("projects", []):
            Project.create(item["title"], item["user_id"],
                           item.get("description", ""), item.get("due_date", ""),
                           id=item["id"])
        for item in data.get("tasks", []):
            Task.create(item["title"], item["project_id"],
                        item.get("status", "pending"),
                        item.get("assigned_to", []), id=item["id"])
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        _clear_all()
        raise StorageError(f"Could not load data: {error}") from error


def save_data(path):
    """Save all model registries to a JSON file."""
    path = Path(path)
    data = {
        "users": [item.to_dict() for item in User.all()],
        "projects": [item.to_dict() for item in Project.all()],
        "tasks": [item.to_dict() for item in Task.all()],
    }

    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)
            file.write("\n")
    except (OSError, TypeError, ValueError) as error:
        raise StorageError(f"Could not save data: {error}") from error
