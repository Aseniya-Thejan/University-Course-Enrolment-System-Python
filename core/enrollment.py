"""Enrollment domain model."""
from typing import List, Tuple
from core.student import Student
from core.course import Course
from patterns.strategy import (
    ValidationContext,
    CompositeValidation,
    PrerequisiteCheck,
    CapacityCheck,
    TimeConflictCheck,
)
from patterns.observer import Subject

class EnrollmentService:
    def __init__(self, notifier: Subject) -> None:
        self._notifier = notifier
        self._validator = CompositeValidation(
            [PrerequisiteCheck(), CapacityCheck(), TimeConflictCheck()]
        )

    def enroll(self, student: Student, course: Course) -> Tuple[bool, List[str]]:
        logs: List[str] = []
        ctx = ValidationContext(student, course)
        ok, vlogs = self._validator.run(ctx)
        logs.extend(vlogs)

        if not ok:
            # Add to waitlist if only capacity failed
            capacity_failed = any("course is full" in line for line in vlogs)
            if capacity_failed and student not in course.waitlist:
                course.waitlist.append(student)
                logs.append(f"   Student {student.id} added to waitlist for {course.code}")
            return False, logs

        # Transaction-like apply: if any step fails later, roll back (simulated)
        try:
            course.add_student(student)
            self._notifier.notify(f"Student {student.id} enrolled in course {course.code}")
            return True, logs
        except Exception as e:
            # Rollback simulation
            if student in course.enrolled:
                course.remove_student(student)
            logs.append(f"   ERROR: {e}. Rolling back enrollment.")
            return False, logs

    def drop(self, student: Student, course: Course) -> None:
        if student in course.enrolled:
            course.remove_student(student)
            self._notifier.notify(f"Student {student.id} dropped course {course.code}")
            # If waitlist has students, auto-enroll the first one
            if course.waitlist:
                next_student = course.waitlist.pop(0)
                # capacity is available now, re-run full validation minus capacity
                ok, _ = self._validator.run(ValidationContext(next_student, course))
                # Since capacity is now available, it should pass unless prereq/conflict fail
                if ok and not course.is_full():
                    course.add_student(next_student)
                    self._notifier.notify(
                        f"A seat opened in {course.code}. Waitlisted student {next_student.id} auto-enrolled"
                    )
                else:
                    self._notifier.notify(
                        f"A seat opened in {course.code}, but waitlisted student {next_student.id} failed validation"
                    )
