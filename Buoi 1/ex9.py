def find_passed_students(student_dict):
    for name, score in student_dict.items():
        if score >= 50:
            print(f"{name}: {score}")

students = {
    "John": 75,
    "Mary": 45,
    "David": 80,
    "Anna": 55
}

find_passed_students(students)