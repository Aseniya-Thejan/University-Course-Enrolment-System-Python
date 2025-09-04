"""Factory pattern implementations."""
from typing import Protocol, Dict, Type
from core.student import Student
from core.faculty import Faculty
from core.admin import Administrator

class IUser(Protocol):
    id: str
    name: str

class UserFactory:
    _registry: Dict[str, Type[IUser]] = {
        "student": Student,
        "faculty": Faculty,
        "administrator": Administrator,
    }

    @classmethod
    def create(cls, user_type: str, name: str, user_id: str) -> IUser:
        user_type = user_type.lower()
        if user_type not in cls._registry:
            raise ValueError(f"Unsupported user type: {user_type}")
        return cls._registry[user_type](name=name, user_id=user_id)

    @classmethod
    def supported_types(cls):
        return list(cls._registry.keys())
