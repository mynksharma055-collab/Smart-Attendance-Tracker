import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os


def run_analytics():
    os.makedirs("charts", exist_ok=True)
    os.makedirs("reports", exist_ok=True)

    students = pd.read_csv("data/students.csv")
    attendance = pd.read_csv("data/attendance.csv")

    # Clean data
    students.drop_duplicates(subset=["roll_number"], inplace=True)
    attendance.drop_duplicates(
        subset=["date", "roll_number", "subject"], inplace=True
    )

    students.fillna("Unknown", inplace=True)
    attendance.dropna(
        subset=["date", "roll_number", "subject", "status"],
        inplace=True
    )

    # Group attendance by student
    summary = attendance.groupby("roll_number").agg(
        Total_Classes=("status", "count"),
        Present=("status", lambda x: (x == "Present").sum())
    ).reset_index()

    summary["Percentage"] = (
        summary["Present"] / summary["Total_Classes"] * 100
    ).round(2)

    # NumPy statistics
    percentages = summary["Percentage"].to_numpy()

    average = np.mean(percentages)
    highest = np.max(percentages)
    lowest = np.min(percentages)

    print("\n===== ANALYTICS SUMMARY =====")
    print(f"Average Attendance: {average:.2f}%")
    print(f"Highest Attendance: {highest:.2f}%")
    print(f"Lowest Attendance: {lowest:.2f}%")

    # Chart 1: Attendance by subject
    subject_data = attendance.groupby(
        "subject"
    )["status"].apply(
        lambda x: (x == "Present").mean() * 100
    )

    plt.figure(figsize=(8, 5))
    subject_data.plot(kind="bar")
    plt.title("Subject-wise Attendance Percentage")
    plt.ylabel("Attendance (%)")
    plt.xlabel("Subject")
    plt.tight_layout()
    plt.savefig("charts/subject_attendance.png")
    plt.close()

    # Chart 2: Daily attendance trend
    attendance["date"] = pd.to_datetime(attendance["date"])

    daily = attendance.groupby("date").apply(
        lambda x: (x["status"] == "Present").mean() * 100,
        include_groups=False
    )

    plt.figure(figsize=(10, 5))
    daily.plot(kind="line", marker="o")
    plt.title("Daily Attendance Trend")
    plt.ylabel("Attendance (%)")
    plt.xlabel("Date")
    plt.tight_layout()
    plt.savefig("charts/daily_attendance.png")
    plt.close()

    # Chart 3: Attendance distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(percentages, bins=10, kde=True)
    plt.title("Student Attendance Distribution")
    plt.xlabel("Attendance Percentage")
    plt.tight_layout()
    plt.savefig("charts/attendance_distribution.png")
    plt.close()

    # Save student summary
    summary.to_csv("reports/student_summary.csv", index=False)

    # Save insights
    with open("reports/insights.txt", "w") as file:
        file.write("SMART ATTENDANCE TRACKER - INSIGHTS\n")
        file.write(f"Average Attendance: {average:.2f}%\n")
        file.write(f"Highest Attendance: {highest:.2f}%\n")
        file.write(f"Lowest Attendance: {lowest:.2f}%\n")
        file.write(
            f"Students below 75%: {(percentages < 75).sum()}\n"
        )

    print("\n3 charts generated successfully!")
    print("Reports saved successfully!")


if __name__ == "__main__":
    run_analytics()
