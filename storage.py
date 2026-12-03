import json
import csv
import os

STUDENT_FILE = "data/students.csv"
ATTENDANCE_FILE = "data/attendance.csv"


def initialize_files():
    os.makedirs("data", exist_ok=True)

    if not os.path.exists(STUDENT_FILE):
        with open(STUDENT_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["roll_number", "name", "email", "course"])

    if not os.path.exists(ATTENDANCE_FILE):
        with open(ATTENDANCE_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["date", "roll_number", "subject", "status"])


def save_student(student, course):
    initialize_files()

    with open(STUDENT_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            student.get_roll_number(),
            student.get_name(),
            student.get_email(),
            course
        ])


def load_students():
    initialize_files()

    with open(STUDENT_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def save_attendance(date, roll_number, subject, status):
    initialize_files()

    with open(ATTENDANCE_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, roll_number, subject, status])


def load_attendance():
    initialize_files()

    with open(ATTENDANCE_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)
def export_data_to_json():
    students = load_students()
    attendance = load_attendance()

    data = {
        "students": students,
        "attendance": attendance
    }

    with open("data/attendance_data.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Data exported to JSON successfully!")
