"""Entry point for the Nexus Enroll application."""
from patterns.factory import UserFactory
from core.notification import NotificationCenter, default_notifiers
from patterns.observer import ConsoleNotifier, EmailNotifier
from core.course import Course
from core.enrollment import EnrollmentService
from patterns.state import GradeContext

def line():
    print()
    print("============================================================")
    print()

def sep():
    print()
    print("------------------------------------------------------------")
    print()

def print_header(title: str):
    print(title)
    line()
    print()

def print_section(title: str):
    print(title)
    line()
    print()

def main():
    print("NEXUS ENROLL UNIVERSITY ENROLLMENT SYSTEM")
    line()
    print()

    # ---------- Factory Method Demo ----------
    print("DEMONSTRATING FACTORY METHOD PATTERN")
    line()
    print("1. Creating users using Factory Method Pattern:")
    student = UserFactory.create("student", "Peter Parker", "ST001")
    faculty = UserFactory.create("faculty", "Dr. Tony Stark", "FC001")
    admin = UserFactory.create("administrator", "Steve Rogers", "AD001")
    print(f"   Created Student: {student.name} (ID: {student.id})")
    print(f"   Created Faculty: {faculty.name} (ID: {faculty.id})")
    print(f"   Created Administrator: {admin.name} (ID: {admin.id})")
    print()
    supported = UserFactory.supported_types()
    print(f"2. Factory supports these user types: {supported}")
    print()
    sep()
    print()

    # ---------- Observer Pattern Setup ----------
    print("DEMONSTRATING OBSERVER PATTERN")
    line()
    print("1. Setting up different types of notification observers:")
    center = NotificationCenter()
    # Attach and show registration lines
    print("   Notification observer added: ConsoleNotifier")
    center.attach(ConsoleNotifier())
    print("   Notification observer added: EmailNotifier")
    center.attach(EmailNotifier())
    print(f"   Active observers: ['ConsoleNotifier', 'EmailNotifier']")
    print()
    print("2. Triggering notification events (Observer Pattern in action):")
    print()
    print("   Simulating student enrollment event...")
    sep()

    # ---------- Data Setup ----------
    cs101 = Course(
        code="CS101",
        title="Intro to Programming",
        instructor_name=faculty.name,
        capacity=2,
        schedule=["Mon 09:00", "Wed 09:00"],
        prerequisites=[],
    )
    cs102 = Course(
        code="CS102",
        title="Data Structures",
        instructor_name="Prof. Lee",
        capacity=3,
        schedule=["Tue 11:00", "Thu 11:00"],
        prerequisites=["CS101"],
    )

    # Pretend other students already filled CS101
    from core.student import Student
    john = Student("John", "ST002")
    mary = Student("Mary", "ST003")
    cs101.add_student(john)
    cs101.add_student(mary)

    # Student has completed CS101 to allow CS102
    student.completed_courses.append("CS101")

    # Enrollment service with strategy + observer
    enrollment = EnrollmentService(center)

    # Try enrolling in full course (CS101)
    ok, logs = enrollment.enroll(student, cs101)
    for l in logs:
        print(f"   {l}")
    print()

    # Try enrolling in CS102 (should pass)
    print("   Simulating enrollment in CS102...")
    sep()
    ok2, logs2 = enrollment.enroll(student, cs102)
    for l in logs2:
        print(f"   {l}")
    if ok2:
        print("   Enrollment successful.")
    print()
    # --------- Simulate a drop to trigger waitlist auto-enroll ----------
    print("   Simulating seat open in CS101 (drop) to trigger notifications...")
    sep()
    enrollment.drop(john, cs101)  # John drops CS101; first waitlisted should auto-enroll if valid
    print()

    # ---------- Grade submission with State Pattern ----------
    print("   Simulating grade submission...")
    sep()
    grade_flow = GradeContext()
    print(f"   [State] Grade status: {grade_flow.label()}")
    grade_flow.submit_for_review()
    print(f"   [State] Grade status: {grade_flow.label()}")
    grade_flow.approve()
    print(f"   [State] Grade status: {grade_flow.label()}")
    # Notify grade submission event
    center.notify(f"Grade A submitted for student {student.id} in course CS101")
    print()
    sep()

    # ---------- Simple Admin Reports ----------
    print("ADMINISTRATIVE REPORTS")
    line()
    print("1. Capacity Report (> 90% full):")
    def fullness(c): return (len(c.enrolled) / c.capacity) if c.capacity else 0.0
    for c in [cs101, cs102]:
        ratio = fullness(c)
        if ratio >= 0.9:
            pct = int(ratio * 100)
            print(f"   - {c.code}: {pct}% full ({c.seats()} seats)")
    print()
    print("2. Faculty Workload:")
    taught = {
        faculty.name: 2,   # demo numbers for the report
        "Prof. Lee": 1,
    }
    for k, v in taught.items():
        print(f"   - {k}: {v} course(s)")
    print()
    sep()
    print("End of Demonstration")

if __name__ == "__main__":
    main()
