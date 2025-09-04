"""State pattern implementations."""
from __future__ import annotations
from typing import Protocol

class GradeContext:
    def __init__(self) -> None:
        self.state: GradeState = Draft()

    def submit_for_review(self) -> None:
        self.state = self.state.to_pending()

    def approve(self) -> None:
        self.state = self.state.to_submitted()

    def label(self) -> str:
        return self.state.label()

class GradeState(Protocol):
    def to_pending(self) -> "GradeState": ...
    def to_submitted(self) -> "GradeState": ...
    def label(self) -> str: ...

class Draft:
    def to_pending(self) -> GradeState:
        return Pending()
    def to_submitted(self) -> GradeState:
        raise RuntimeError("Cannot go to Submitted from Draft")
    def label(self) -> str:
        return "Draft"

class Pending:
    def to_pending(self) -> GradeState:
        return self
    def to_submitted(self) -> GradeState:
        return Submitted()
    def label(self) -> str:
        return "Pending"

class Submitted:
    def to_pending(self) -> GradeState:
        return self
    def to_submitted(self) -> GradeState:
        return self
    def label(self) -> str:
        return "Submitted"
