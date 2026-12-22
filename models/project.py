
"""Project model."""
from datetime import date

from .base import Model, require_text
from .task import Task


class Project(Model):
    """A project owned by one user, holding many tasks."""

    def __init__(self, title, user_id, description="", due_date="", id=None):
        """Create a project."""
        self.title = title
        self.user_id = user_id
        self.description = description
        self.due_date = due_date
        self._assign_id(id)

    @property
    def title(self):
        """The project title."""
        return self._title

    @title.setter
    def title(self, value):
        """Reject empty titles."""
        self._title = require_text(value, "Title")

    @property
    def due_date(self):
        """Due date as YYYY-MM-DD, or an empty string."""
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        """Accept a blank value or a valid ISO date."""
        if value:
            try:
                value = date.fromisoformat(value).isoformat()
            except ValueError:
                raise ValueError("Due date must be a real date: YYYY-MM-DD.")
        self._due_date = value

    @classmethod
    def find_by_title(cls, title):
        """Return the project with this title (ignoring case), or None."""
        key = title.strip().lower()
        return next((p for p in cls._registry if p.title.lower() == key), None)

    def tasks(self):
        """Return the tasks in this project."""
        return [t for t in Task.all() if t.project_id == self.id]

    def find_task(self, title):
        """Return this project's task with the given title, or None."""
        key = title.strip().lower()
        return next((t for t in self.tasks() if t.title.lower() == key), None)

    def to_dict(self):
        """Convert to a JSON-friendly dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "user_id": self.user_id,
            "description": self.description,
            "due_date": self.due_date,
        }

    def __str__(self):
        """Readable description for CLI output."""
        return f"#{self.id} {self.title}"