import csv
from datetime import date
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Step 1: Get student information and save it in grades.csv
name = input("Enter student name: ")
student_id = input("Enter student ID: ")
grade = float(input("Enter student grade: "))

with open("grades.csv", "a", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow([student_id, name, grade])

# Step 2: Read grades.csv and calculate the class average
def calculate_average():
    grades = []

    with open("grades.csv", "r", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            grades.append(float(row[2]))

    if grades:
        return sum(grades) / len(grades)

    return 0

average = calculate_average()

# Step 3: Save the average and current date in report.txt
today = date.today()

with open("report.txt", "w", encoding="utf-8") as file:
    file.write(f"Date: {today}\n")
    file.write(f"Class Average: {average:.2f}\n")

print("Student information saved successfully.")
print(f"Class Average: {average:.2f}")
print("Report saved successfully.")