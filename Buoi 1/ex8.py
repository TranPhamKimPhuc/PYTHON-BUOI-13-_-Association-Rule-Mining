def display_student(student_data):
    print(f"Name: {student_data['name']}")
    print(f"Age: {student_data['age']}")
    print(f"Major: {student_data['major']}")
    print(f"Score: {student_data['score']}")

student = {
    "name": "John",
    "age": 20,
    "major": "Information Technology",
    "score": 85
}

display_student(student)