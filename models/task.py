
"""Task model."""
from .base import Model, require_text


class Task(Model):
    """A task in one project, with any number of contributors."""

    STATUSES = ("pending", "in-progress", "complete")

    def __init__(self, title, project_id, status="pending",
                 assigned_to=None, id=None):
        """Create a task. assigned_to is a list of user IDs."""
        self.title = title
        self.project_id = project_id
        self.status = status
        self.assigned_to = list(assigned_to or [])
        self._assign_id(id)

    @property
    def title(self):
        """The task title."""
        return self._title

    @title.setter
    def title(self, value):
        """Reject empty titles."""
        self._title = require_text(value, "Title")

    @property
    def status(self):
        """Current status of the task."""
        return self._status

    @status.setter
    def status(self, value):
        """Only allow the known statuses."""
        if value not in self.STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(self.STATUSES)}")
        self._status = value

    def assign(self, user_id):
        """Add a contributor, ignoring duplicates."""
        if user_id not in self.assigned_to:
            self.assigned_to.append(user_id)

    def complete(self):
        """Mark the task as complete."""
        self.status = "complete"

    def to_dict(self):
        """Convert to a JSON-friendly dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project_id,
            "status": self.status,
            "assigned_to": self.assigned_to,
        }

    def __str__(self):
        """Readable description for CLI output."""
        return f"#{self.id} {self.title} [{self.status}]"