"""Faculty domain model."""
from typing import Dict
from .user import User

class Faculty(User):
    def __init__(self, name: str, user_id: str) -> None:
        super().__init__(name, user_id)
        self.courses_taught: Dict[str, str] = {}  # code -> title
