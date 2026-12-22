"""Shared behaviour for all stored models."""


class Model:
    """Gives each subclass its own registry and ID counter."""

    def __init_subclass__(cls, **kwargs):
        """Create a separate registry and counter for every subclass."""
        super().__init_subclass__(**kwargs)
        cls._registry = []
        cls._next_id = 1

    def _assign_id(self, record_id=None):
        """Set the ID, using the class counter when none is given."""
        cls = type(self)
        self.id = cls._next_id if record_id is None else int(record_id)
        cls._next_id = max(cls._next_id, self.id + 1)

    @classmethod
    def create(cls, *args, **kwargs):
        """Build an object and add it to the registry."""
        item = cls(*args, **kwargs)
        cls._registry.append(item)
        return item

    @classmethod
    def all(cls):
        """Return a copy of every stored object."""
        return list(cls._registry)

    @classmethod
    def find_by_id(cls, record_id):
        """Return the object with this ID, or None."""
        return next((i for i in cls._registry if i.id == record_id), None)

    @classmethod
    def clear(cls):
        """Empty the registry and reset the counter."""
        cls._registry.clear()
        cls._next_id = 1


def require_text(value, field):
    """Return the stripped text, or raise ValueError if it is empty."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} cannot be empty.")
    return value.strip()