"""Strategy pattern implementations."""
from __future__ import annotations
from typing import Protocol, List
from core.student import Student
from core.course import Course

class ValidationContext:
    def __init__(self, student: Student, course: Course) -> None:
        self.student = student
        self.course = course

class ValidationStrategy(Protocol):
    name: str
    def validate(self, ctx: ValidationContext) -> (bool, str): ...

class PrerequisiteCheck:
    name = "Prerequisite check"
    def validate(self, ctx: ValidationContext):
        missing = [c for c in ctx.course.prerequisites if c not in ctx.student.completed_courses]
        if missing:
            return False, f"FAILED (missing prerequisites: {', '.join(missing)})"
        return True, "PASSED"

class CapacityCheck:
    name = "Capacity check"
    def validate(self, ctx: ValidationContext):
        if ctx.course.is_full():
            return False, "FAILED (course is full)"
        return True, "PASSED"

class TimeConflictCheck:
    name = "Time conflict check"
    def validate(self, ctx: ValidationContext):
        for slot in ctx.course.schedule:
            if slot in ctx.student.current_timeslots():
                return False, f"FAILED (time conflict at {slot})"
        return True, "PASSED"

class CompositeValidation:
    def __init__(self, strategies: List[ValidationStrategy]) -> None:
        self._strategies = strategies

    def run(self, ctx: ValidationContext) -> (bool, List[str]):
        logs: List[str] = []
        for s in self._strategies:
            ok, msg = s.validate(ctx)
            logs.append(f"[Validation] {s.name}... {msg}")
            if not ok:
                return False, logs
        return True, logs
