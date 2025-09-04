"""Observer pattern implementations."""
from typing import List, Protocol


class Observer(Protocol):
    def update(self, message: str) -> None: ...


class Subject:
    def __init__(self) -> None:
        self._observers: List[Observer] = []

    def attach(self, observer: Observer) -> None:
        self._observers.append(observer)

    def detach(self, observer: Observer) -> None:
        self._observers = [o for o in self._observers if o is not observer]

    def notify(self, message: str) -> None:
        for obs in self._observers:
            obs.update(message)


class ConsoleNotifier:
    def update(self, message: str) -> None:
        # Add a blank line before console notifications for clarity
        print()
        print(f"[ConsoleNotifier] {message}")


class EmailNotifier:
    def __init__(self, to_address: str = "admin@university.edu") -> None:
        self.to_address = to_address

    def update(self, message: str) -> None:
        # Add a blank line before email notifications for clarity
        print()
        print(f"[EmailNotifier] {message}")
        print(f"[EMAIL to {self.to_address}] {message}")
