
students = {
    "student1": {
        'name': 'Bolaji', 
        'age': 19, 
        'grade': 87.0
        },
    "student2": {
        'name': 'Chioma', 
        'age': 17, 
        'grade': 91.5
        },
    "student3": {
        'name': 'Abdul', 
        'age': 19, 
        'grade': 83.0
        },
    "student4": {
        'name': 'Anna',
        'age': 18, 
        'grade': 96.5
        },
    "student5": {
        'name': 'Jo', 
        'age': 20, 
        'grade': 90.0
        },
}

def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    grade = float(input("Enter student grade: "))

    student = {
        "name": name,
        "age": age,
        "grade": grade
    }
    students.append(student)
    print(f"Student with name: {name} nas been added succesfully! ")


def view_students():
    if not students:
        print("No students found")
        return None
    print("Student list")
    for idx, student in enumerate(students, start=1):
        print(f"ID: {idx}. Name: {student['name']}, Age: {student['age']}, Grade: {student['grade']}")
    print()


def get_average_grade():
    for student in students:
        total = sum(student["grade"])
        average = total / len(students)
        print(f"Average Grade: {average:.2f}")
        return average