students = {
    "Amir": {
        "Python": 18,
        "Math": 16,
        "English": 19
    },
    "Ali": {
        "Python": 15,
        "Math": 17,
        "English": 14
    },
    "Reza": {
        "Python": 20,
        "Math": 19,
        "English": 18
    }
}

for student, grades in students.items():
    total = 0

    for subject, grade in grades.items():
        total += grade

    average = total / len(grades)

    print(student, "Average:", average)