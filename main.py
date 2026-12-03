from models import Student, UGStudent
from exceptions import validate_roll_number, InvalidRollNumberError
from storage import initialize_files, save_student, load_students, load_attendance, export_data_to_json
from attendance import (
    mark_attendance,
    view_attendance,
    calculate_attendance,
    show_defaulters
)


def add_student():
    try:
        roll = input("Enter Roll Number: ").strip()
        validate_roll_number(roll)

        students = load_students()

        for student in students:
            if student["roll_number"] == roll:
                print("Student already exists!")
                return

        name = input("Enter Student Name: ").strip()
        email = input("Enter Email: ").strip()
        course = input("Enter Course: ").strip()

        if not name or not email or not course:
            print("All fields are required!")
            return

        student = UGStudent(roll, name, email, course)
        save_student(student, course)

        print("Student added successfully!")

    except InvalidRollNumberError as error:
        print(f"Error: {error}")


def view_students():
    students = load_students()

    if not students:
        print("No students found!")
        return

    print("\n--- Student List ---")

    for student in students:
        print(
            f"Roll: {student['roll_number']} | "
            f"Name: {student['name']} | "
            f"Email: {student['email']} | "
            f"Course: {student['course']}"
        )


def search_student():
    roll = input("Enter Roll Number: ").strip()

    for student in load_students():
        if student["roll_number"] == roll:
            print("\nStudent Found!")
            print(student)
            return

    print("Student not found!")


def main():
    initialize_files()

    while True:
        print("\n===== SMART ATTENDANCE TRACKER =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Mark Attendance")
        print("5. View Attendance")
        print("6. Attendance Percentage")
        print("7. Defaulter List")
        print("8. Exit")
        print("9. Show Course Details (Tuple)")
        print("10. Show Unique Subjects (Set)")
        print("11. Sort Students by Name (Lambda)")
        print("12. Show Attendance Summary (Dictionary)")
        print("13. Export Data to JSON")
        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_student()
            elif choice == 2:
                view_students()
            elif choice == 3:
                search_student()
            elif choice == 4:
                mark_attendance()
            elif choice == 5:
                view_attendance()
            elif choice == 6:
                calculate_attendance()
            elif choice == 7:
                show_defaulters()
            elif choice == 8:
                print("Thank you for using Smart Attendance Tracker!")
                break
            elif choice == 9:
                show_course_details()
            elif choice == 10:
                show_unique_subjects()
            elif choice == 11:
                show_sorted_students()
            elif choice == 12:
                show_attendance_dictionary()
            elif choice == 13:
                export_data_to_json()
            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a valid number!")


# Tuple example
def show_course_details():
    course_details = ("B.Tech CSE AI & ML", "K.R. Mangalam University", 2030)
    print("\nCourse Details (Tuple):")
    print("Course:", course_details[0])
    print("University:", course_details[1])
    print("Graduation Year:", course_details[2])


# Set example
def show_unique_subjects():
    records = load_attendance()
    subjects = {record["subject"] for record in records}

    print("\nUnique Subjects (Set):")
    for subject in sorted(subjects):
        print(subject)


# Lambda example
def show_sorted_students():
    students = load_students()

    sorted_students = sorted(
        students,
        key=lambda student: student["name"].lower()
    )

    print("\nStudents Sorted by Name (Lambda):")
    for student in sorted_students[:10]:
        print(student["name"], "-", student["roll_number"])
# Dictionary example
def show_attendance_dictionary():
    records = load_attendance()

    attendance_summary = {}

    for record in records:
        roll = record["roll_number"]

        if roll not in attendance_summary:
            attendance_summary[roll] = {
                "Present": 0,
                "Absent": 0
            }

        attendance_summary[roll][record["status"]] += 1

    print("\nAttendance Summary (Dictionary):")

    for roll, details in list(attendance_summary.items())[:10]:
        print(
            f"Roll: {roll} | "
            f"Present: {details['Present']} | "
            f"Absent: {details['Absent']}"
        )
if __name__ == "__main__":
    main()
