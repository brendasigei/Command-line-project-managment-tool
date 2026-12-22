
"""User model."""
from .base import Model
from .person import Person
from .project import Project


class User(Person, Model):
    """A user who owns many projects."""

    def __init__(self, name, email="", id=None):
        """Create a user."""
        super().__init__(name, email)
        self._assign_id(id)

    @classmethod
    def find_by_name(cls, name):
        """Return the user with this name (ignoring case), or None."""
        key = name.strip().lower()
        return next((u for u in cls._registry if u.name.lower() == key), None)

    def projects(self):
        """Return the projects owned by this user."""
        return [p for p in Project.all() if p.user_id == self.id]

    def to_dict(self):
        """Convert to a JSON-friendly dictionary."""
        return {"id": self.id, "name": self.name, "email": self.email}

    def __str__(self):
        """Readable description for CLI output."""
        return f"#{self.id} {self.name}"