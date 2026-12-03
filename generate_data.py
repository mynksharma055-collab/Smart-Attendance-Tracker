import csv
import random
from datetime import date, timedelta
import os

os.makedirs("data", exist_ok=True)

random.seed(42)

students = []

names = [
    "Aarav", "Vivaan", "Aditya", "Arjun", "Reyansh",
    "Ayaan", "Krishna", "Ishaan", "Rohan", "Rahul",
    "Priya", "Ananya", "Aadhya", "Saanvi", "Diya",
    "Ira", "Myra", "Sara", "Kavya", "Meera"
]

with open("data/students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["roll_number", "name", "email", "course"])

    for i in range(1, 51):
        name = random.choice(names) + str(i)
        roll = str(100 + i)
        email = f"student{i}@gmail.com"
        course = "B.Tech CSE AI & ML"

        writer.writerow([roll, name, email, course])
        students.append(roll)

subjects = ["Python", "Mathematics", "Electronics", "Programming"]

with open("data/attendance.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["date", "roll_number", "subject", "status"])

    start_date = date.today() - timedelta(days=29)

    for day in range(30):
        current_date = start_date + timedelta(days=day)

        for roll in students:
            for subject in subjects:
                status = random.choices(
                    ["Present", "Absent"],
                    weights=[80, 20]
                )[0]

                writer.writerow([
                    current_date.isoformat(),
                    roll,
                    subject,
                    status
                ])

print("Sample data generated successfully!")
print("50 students and 6000 attendance records created.")
