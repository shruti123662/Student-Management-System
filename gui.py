
import tkinter as tk
from main import add_student, view_students, search_student, update_student, delete_student

root = tk.Tk()
root.title("Student Management System")
root.geometry("800x600")
root.configure(bg="#E4E2D4")


# Main Heading
heading = tk.Label(
    root,
    text="Student Management System",
    font=("Arial", 22, "bold"),
    bg="#E4E2D4",
    fg="#1e3a5f"
)
heading.pack(pady=30)

def open_add_window():
    add_window = tk.Toplevel(root)
    add_window.title("Add Student")
    add_window.geometry("400x450")
    add_window.configure(bg="#E4E2D4")

    tk.Label(add_window, text="Add New Student",
             font=("Arial", 18, "bold"),
             bg="#E4E2D4").pack(pady=15)

    fields = ["Student ID", "Name", "Age", "Course", "Marks"]
    entries = {}

    for field in fields:
        tk.Label(add_window, text=field,
                 bg="#E4E2D4").pack()

        entry = tk.Entry(add_window)
        entry.pack(pady=5)
        entries[field] = entry

    def save():
        student = {
            "id": entries["Student ID"].get(),
            "name": entries["Name"].get(),
            "age": int(entries["Age"].get()),
            "course": entries["Course"].get(),
            "marks": float(entries["Marks"].get())
        }

        add_student(student)
        tk.Label(add_window, text="Student Added Successfully!",
                 fg="green", bg="#E4E2D4").pack(pady=10)

    tk.Button(add_window, text="Save Student",
              command=save).pack(pady=15)


# Add Student Button
add_btn = tk.Button(
    root,
    text="Add Student",
    font=("Arial", 14),
    width=20,
    bg="#1e3a5f",
    fg="white",
    command=open_add_window
)
add_btn.pack(pady=10)

def open_view_window():
    view_window = tk.Toplevel(root)
    view_window.title("View Students")
    view_window.geometry("500x400")

    students = view_students()

    if len(students) == 0:
        tk.Label(view_window, text="No student records found!",
                 font=("Arial", 14)).pack(pady=20)

    else:
        for student in students:
            details = (
                f"ID: {student['id']} | "
                f"Name: {student['name']} | "
                f"Age: {student['age']} | "
                f"Course: {student['course']} | "
                f"Marks: {student['marks']}"
            )

            tk.Label(view_window, text=details,
                     font=("Arial", 11)).pack(pady=8)

# View Students Button
view_btn = tk.Button(
    root,
    text="View Students",
    font=("Arial", 14),
    width=20,
    bg="#1e3a5f",
    fg="white",
     command=open_view_window
)
view_btn.pack(pady=10)

def open_search_window():
    search_window = tk.Toplevel(root)
    search_window.title("Search Student")
    search_window.geometry("400x300")

    tk.Label(search_window, text="Enter Student ID",
             font=("Arial", 14)).pack(pady=15)

    id_entry = tk.Entry(search_window)
    id_entry.pack(pady=10)

    def search():
        student = search_student(id_entry.get())

        if student:
            result = (
                f"ID: {student['id']}\n"
                f"Name: {student['name']}\n"
                f"Age: {student['age']}\n"
                f"Course: {student['course']}\n"
                f"Marks: {student['marks']}"
            )
        else:
            result = "Student not found!"

        tk.Label(search_window, text=result,
                 font=("Arial", 12)).pack(pady=10)

    tk.Button(search_window, text="Search",
              command=search).pack(pady=10)
    
# Search Student Button
search_btn = tk.Button(
    root,
    text="Search Student",
    font=("Arial", 14),
    width=20,
    bg="#1e3a5f",
    fg="white",
    command=open_search_window
)
search_btn.pack(pady=10)

def open_update_window():
    update_window = tk.Toplevel(root)
    update_window.title("Update Student")
    update_window.geometry("400x450")

    tk.Label(update_window, text="Enter Student ID").pack(pady=5)

    id_entry = tk.Entry(update_window)
    id_entry.pack(pady=5)

    fields = ["Name", "Age", "Course", "Marks"]
    entries = {}

    for field in fields:
        tk.Label(update_window, text=field).pack()

        entry = tk.Entry(update_window)
        entry.pack(pady=5)
        entries[field] = entry

    def update():
        student_id = id_entry.get()

        updated_data = {
            "name": entries["Name"].get(),
            "age": int(entries["Age"].get()),
            "course": entries["Course"].get(),
            "marks": float(entries["Marks"].get())
        }

        result = update_student(student_id, updated_data)

        if result:
            message = "Student Updated Successfully!"
        else:
            message = "Student not found!"

        tk.Label(update_window, text=message).pack(pady=10)

    tk.Button(update_window, text="Update",
              command=update).pack(pady=10)
    
# Update Student Button
update_btn = tk.Button(
    root,
    text="Update Student",
    font=("Arial", 14),
    width=20,
    bg="#1e3a5f",
    fg="white",
    command=open_update_window
)
update_btn.pack(pady=10)

def open_delete_window():
    delete_window = tk.Toplevel(root)
    delete_window.title("Delete Student")
    delete_window.geometry("400x250")

    tk.Label(
        delete_window,
        text="Enter Student ID",
        font=("Arial", 14)
    ).pack(pady=15)

    id_entry = tk.Entry(delete_window)
    id_entry.pack(pady=10)

    def delete():
        student_id = id_entry.get()

        result = delete_student(student_id)

        if result:
            message = "Student Deleted Successfully!"
        else:
            message = "Student not found!"

        tk.Label(
            delete_window,
            text=message
        ).pack(pady=10)

    tk.Button(
        delete_window,
        text="Delete",
        command=delete
    ).pack(pady=10)
    
# Delete Student Button
delete_btn = tk.Button(
    root,
    text="Delete Student",
    font=("Arial", 14),
    width=20,
    bg="#1e3a5f",
    fg="white",
    command=open_delete_window
  
)
delete_btn.pack(pady=10)


# Exit Button
exit_btn = tk.Button(
    root,
    text="Exit",
    font=("Arial", 14),
    width=20,
    bg="#8B0000",
    fg="white",
    command=root.destroy
)
exit_btn.pack(pady=10)


root.mainloop()
