"""Course domain model."""
from typing import List
from core.student import Student

class Course:
    def __init__(
        self,
        code: str,
        title: str,
        instructor_name: str,
        capacity: int,
        schedule: List[str],
        prerequisites: List[str] | None = None,
    ) -> None:
        self.code = code
        self.title = title
        self.instructor_name = instructor_name
        self.capacity = capacity
        self.schedule = schedule
        self.prerequisites = prerequisites or []
        self.enrolled: List[Student] = []
        self.waitlist: List[Student] = []

    def is_full(self) -> bool:
        return len(self.enrolled) >= self.capacity

    def seats(self) -> str:
        return f"{len(self.enrolled)}/{self.capacity}"

    def add_student(self, s: Student) -> None:
        self.enrolled.append(s)
        s.enrolled_course_codes.append(self.code)
        s.add_timeslots(self.schedule)

    def remove_student(self, s: Student) -> None:
        self.enrolled = [x for x in self.enrolled if x.id != s.id]
        s.enrolled_course_codes = [c for c in s.enrolled_course_codes if c != self.code]
        s.remove_timeslots(self.schedule)
