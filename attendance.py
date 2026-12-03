
from datetime import datetime
from storage import load_students, load_attendance, save_attendance


def mark_attendance():
    students = load_students()

    if not students:
        print("Please add students first!")
        return

    roll = input("Enter Student Roll Number: ").strip()

    student = None

    for item in students:
        if item["roll_number"] == roll:
            student = item
            break

    if student is None:
        print("Student not found!")
        return

    subject = input("Enter Subject Name: ").strip()

    if not subject:
        print("Subject cannot be empty!")
        return

    date = input("Enter Date (YYYY-MM-DD) or press Enter for today: ").strip()

    if date == "":
        date = datetime.now().strftime("%Y-%m-%d")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format!")
        return

    existing = load_attendance()

    for record in existing:
        if (
            record["date"] == date
            and record["roll_number"] == roll
            and record["subject"].lower() == subject.lower()
        ):
            print("Attendance already marked for this subject and date!")
            return

    status = input("Enter P for Present or A for Absent: ").strip().upper()

    if status == "P":
        status = "Present"
    elif status == "A":
        status = "Absent"
    else:
        print("Invalid attendance status!")
        return

    save_attendance(date, roll, subject, status)

    print(f"\nAttendance marked successfully for {student['name']}!")
    print(f"Subject: {subject}")
    print(f"Date: {date}")
    print(f"Status: {status}")


def view_attendance():
    records = load_attendance()

    if not records:
        print("No attendance records found!")
        return

    print("\n--- Attendance Records ---")

    for record in records:
        print(
            f"Date: {record['date']} | "
            f"Roll: {record['roll_number']} | "
            f"Subject: {record['subject']} | "
            f"Status: {record['status']}"
        )


def calculate_attendance():
    students = load_students()
    records = load_attendance()

    if not records:
        print("No attendance records available!")
        return

    print("\n===== ATTENDANCE PERCENTAGE =====")

    for student in students:
        roll = student["roll_number"]

        student_records = [
            record for record in records
            if record["roll_number"] == roll
        ]

        total = len(student_records)

        if total == 0:
            continue

        present = sum(
            1 for record in student_records
            if record["status"] == "Present"
        )

        absent = total - present
        percentage = (present / total) * 100

        print(f"\nName: {student['name']}")
        print(f"Roll Number: {roll}")
        print(f"Total Classes: {total}")
        print(f"Present: {present}")
        print(f"Absent: {absent}")
        print(f"Attendance: {percentage:.2f}%")

        if percentage < 75:
            print("WARNING: Defaulter! Attendance below 75%.")


def show_defaulters():
    students = load_students()
    records = load_attendance()

    print("\n===== DEFAULTER LIST =====")

    found = False

    for student in students:
        roll = student["roll_number"]

        student_records = [
            record for record in records
            if record["roll_number"] == roll
        ]

        total = len(student_records)

        if total == 0:
            continue

        present = sum(
            1 for record in student_records
            if record["status"] == "Present"
        )

        percentage = (present / total) * 100

        if percentage < 75:
            print(
                f"{student['name']} | Roll: {roll} | "
                f"Attendance: {percentage:.2f}%"
            )
            found = True

    if not found:
        print("No defaulters found!")


# Recursive function using divide and conquer
def count_present_recursively(records):
    if len(records) == 0:
        return 0

    if len(records) == 1:
        return 1 if records[0]["status"] == "Present" else 0

    middle = len(records) // 2

    left_count = count_present_recursively(records[:middle])
    right_count = count_present_recursively(records[middle:])

    return left_count + right_count

