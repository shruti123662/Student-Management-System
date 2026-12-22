
import json
import os

FILE = os.path.join(os.path.dirname(__file__), "students.json")


def load_students():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as file:
        data = json.load(file)

    return data["students"]


def save_students(students):
    with open(FILE, "w") as file:
        json.dump({"students": students}, file, indent=4)


def add_student(student):
    students = load_students()
    students.append(student)
    save_students(students)


def view_students():
    return load_students()


def search_student(student_id):
    students = load_students()

    for student in students:
        if student["id"] == student_id:
            return student

    return None


def update_student(student_id, updated_data):
    students = load_students()

    for student in students:
        if student["id"] == student_id:
            student.update(updated_data)
            save_students(students)
            return True

    return False


def delete_student(student_id):
    students = load_students()

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students(students)
            return True

    return False
