"""User domain model."""
class User:
    def __init__(self, name: str, user_id: str) -> None:
        self.name = name
        self.id = user_id

    def __repr__(self) -> str:
        return f"{self.name} ({self.id})"
