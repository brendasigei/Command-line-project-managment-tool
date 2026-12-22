
"""Base class for people."""
from .base import require_text


class Person:
    """A person with a name and an optional email."""

    def __init__(self, name, email=""):
        """Store the name and email through their setters."""
        self.name = name
        self.email = email

    @property
    def name(self):
        """The person's name."""
        return self._name

    @name.setter
    def name(self, value):
        """Reject empty names."""
        self._name = require_text(value, "Name")

    @property
    def email(self):
        """The person's email address."""
        return self._email

    @email.setter
    def email(self, value):
        """Allow a blank email, otherwise check its basic shape."""
        value = value.strip()
        if value:
            local, at, domain = value.partition("@")
            if not (local and at and "." in domain):
                raise ValueError(f"Invalid email: {value}")
        self._email = value