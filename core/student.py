"""Student domain model."""
from typing import List
from .user import User

class Student(User):
    def __init__(self, name: str, user_id: str) -> None:
        super().__init__(name, user_id)
        self.completed_courses: List[str] = []
        self.enrolled_course_codes: List[str] = []
        self._timeslots: List[str] = []

    def current_timeslots(self) -> List[str]:
        return list(self._timeslots)

    def add_timeslots(self, slots: List[str]) -> None:
        for s in slots:
            if s not in self._timeslots:
                self._timeslots.append(s)

    def remove_timeslots(self, slots: List[str]) -> None:
        self._timeslots = [s for s in self._timeslots if s not in slots]
