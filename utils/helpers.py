"""Lookup, uniqueness, and table-output helpers."""


def ensure_unique(existing, kind, excluded=None):
    """Raise ValueError if existing is another record of the requested kind."""
    if existing is not None and existing is not excluded:
        raise ValueError(f"{kind} already exists.")


def get_user(name):
    """Find a user by name, or raise a descriptive ValueError."""
    from models import User

    user = User.find_by_name(name)
    if user is None:
        raise ValueError(f"User not found: {name}")
    return user


def get_project(title):
    """Find a project by title, or raise a descriptive ValueError."""
    from models import Project

    project = Project.find_by_title(title)
    if project is None:
        raise ValueError(f"Project not found: {title}")
    return project


def get_task(project_title, task_title):
    """Find a task inside a project, or raise a descriptive ValueError."""
    project = get_project(project_title)
    task = project.find_task(task_title)
    if task is None:
        raise ValueError(f"Task not found: {task_title}")
    return task


def print_table(headers, rows):
    """Print a simple space-separated table with a header."""
    headers = [str(header) for header in headers]
    rows = [["" if value is None else str(value) for value in row] for row in rows]

    if not headers:
        return

    widths = [len(header) for header in headers]
    for row in rows:
        for index, value in enumerate(row):
            widths[index] = max(widths[index], len(value))

    print("  ".join(header.ljust(widths[index]) for index, header in enumerate(headers)))
    print("  ".join("-" * width for width in widths))
    for row in rows:
        padded = (row[index].ljust(widths[index]) if index < len(row) else "".ljust(widths[index])
                  for index in range(len(headers)))
        print("  ".join(padded))
