"""Notification domain model."""
from patterns.observer import Subject, ConsoleNotifier, EmailNotifier

class NotificationCenter(Subject):
    pass

def default_notifiers(center: NotificationCenter):
    # Helper to add two observers and print registration lines
    print("   Notification observer added: ConsoleNotifier")
    center.attach(ConsoleNotifier())
    print("   Notification observer added: EmailNotifier")
    center.attach(EmailNotifier())
