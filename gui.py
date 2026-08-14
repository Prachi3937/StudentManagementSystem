import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE_NAME = "students.json"


# ---------- DATA FUNCTIONS ----------

def load_students():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []


def save_students(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


students = load_students()


# ---------- MAIN WINDOW ----------

root = tk.Tk()
root.geometry("1200x700")
root.minsize(1000, 600)
root.title("Student Management System")
root.geometry("1100x700")
root.configure(bg="#151a21")


# ---------- COLORS ----------

BG = "#151a21"
CARD = "#202733"
BLUE = "#1976b9"
LIGHT_BLUE = "#2d8bd0"
WHITE = "#ffffff"
GRAY = "#aeb7c2"


# ---------- FUNCTIONS ----------

def refresh_table():
    for item in table.get_children():
        table.delete(item)

    for student in students:
        table.insert(
            "",
            "end",
            values=(
                student.get("roll_no", ""),
                student.get("name", ""),
                student.get("age", ""),
                student.get("course", "")
            )
        )

    update_statistics()


def update_statistics():
    total = len(students)

    courses = set()
    ages = []

    for student in students:
        courses.add(student.get("course", ""))
        try:
            ages.append(int(student.get("age", 0)))
        except:
            pass

    average = sum(ages) / len(ages) if ages else 0

    total_label.config(text=str(total))
    course_label.config(text=str(len(courses)))
    age_label.config(text=f"{average:.1f}")


def add_student():
    window = tk.Toplevel(root)
    window.title("Add Student")
    window.geometry("400x350")
    window.configure(bg=BG)

    tk.Label(
        window,
        text="Add Student",
        font=("Arial", 20, "bold"),
        bg=BG,
        fg=WHITE
    ).pack(pady=20)

    fields = {}

    for text in ["Roll No", "Name", "Age", "Course"]:
        tk.Label(
            window,
            text=text,
            bg=BG,
            fg=WHITE
        ).pack()

        entry = tk.Entry(window, width=30)
        entry.pack(pady=5)
        fields[text] = entry

    def save():
        try:
            roll = int(fields["Roll No"].get())
            age = int(fields["Age"].get())
        except ValueError:
            messagebox.showerror("Error", "Roll No and Age must be numbers.")
            return

        if not fields["Name"].get() or not fields["Course"].get():
            messagebox.showerror("Error", "Please fill all fields.")
            return

        for student in students:
            if student["roll_no"] == roll:
                messagebox.showerror("Error", "Roll No already exists.")
                return

        students.append({
            "roll_no": roll,
            "name": fields["Name"].get(),
            "age": age,
            "course": fields["Course"].get()
        })

        save_students(students)
        refresh_table()

        messagebox.showinfo("Success", "Student added successfully!")
        window.destroy()

    tk.Button(
        window,
        text="Save Student",
        command=save,
        bg=BLUE,
        fg=WHITE,
        width=20
    ).pack(pady=20)


def delete_student():
    selected = table.selection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a student.")
        return

    values = table.item(selected[0])["values"]
    roll = int(values[0])

    confirm = messagebox.askyesno(
        "Delete Student",
        "Are you sure you want to delete this student?"
    )

    if confirm:
        students[:] = [
            student for student in students
            if student["roll_no"] != roll
        ]

        save_students(students)
        refresh_table()

        messagebox.showinfo("Success", "Student deleted successfully!")


def update_student():
    selected = table.selection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a student.")
        return

    values = table.item(selected[0])["values"]
    roll = int(values[0])

    student = next(
        (s for s in students if s["roll_no"] == roll),
        None
    )

    if student is None:
        return

    window = tk.Toplevel(root)
    window.title("Update Student")
    window.geometry("400x350")
    window.configure(bg=BG)

    tk.Label(
        window,
        text="Update Student",
        font=("Arial", 20, "bold"),
        bg=BG,
        fg=WHITE
    ).pack(pady=20)

    fields = {}

    for text, value in [
        ("Name", student["name"]),
        ("Age", student["age"]),
        ("Course", student["course"])
    ]:
        tk.Label(
            window,
            text=text,
            bg=BG,
            fg=WHITE
        ).pack()

        entry = tk.Entry(window, width=30)
        entry.insert(0, value)
        entry.pack(pady=5)

        fields[text] = entry

    def save_update():
        try:
            student["age"] = int(fields["Age"].get())
        except ValueError:
            messagebox.showerror("Error", "Age must be a number.")
            return

        student["name"] = fields["Name"].get()
        student["course"] = fields["Course"].get()

        save_students(students)
        refresh_table()

        messagebox.showinfo(
            "Success",
            "Student updated successfully!"
        )

        window.destroy()

    tk.Button(
        window,
        text="Update Student",
        command=save_update,
        bg=BLUE,
        fg=WHITE,
        width=20
    ).pack(pady=20)


def search_student():
    search = search_entry.get().lower()

    for item in table.get_children():
        table.delete(item)

    for student in students:
        if (
            search in str(student["roll_no"]).lower()
            or search in student["name"].lower()
        ):
            table.insert(
                "",
                "end",
                values=(
                    student["roll_no"],
                    student["name"],
                    student["age"],
                    student["course"]
                )
            )


def show_all():
    search_entry.delete(0, tk.END)
    refresh_table()


# ---------- SIDEBAR ----------

sidebar = tk.Frame(root, bg="#11161c", width=210)
sidebar.pack(side="left", fill="y")

tk.Label(
    sidebar,
    text="🎓 STUDENT HUB",
    font=("Arial", 20, "bold"),
    bg="#11161c",
    fg=LIGHT_BLUE
).pack(pady=(30, 10))

tk.Label(
    sidebar,
    text="Student Management System",
    bg="#11161c",
    fg=GRAY
).pack(pady=(0, 30))


def sidebar_button(text, command):
    tk.Button(
        sidebar,
        text=text,
        command=command,
        bg=BLUE,
        fg=WHITE,
        activebackground=LIGHT_BLUE,
        activeforeground=WHITE,
        relief="flat",
        font=("Arial", 11, "bold"),
        width=20,
        height=2
    ).pack(pady=8)


sidebar_button("⌂  Dashboard", show_all)
sidebar_button("♟  Students", show_all)
sidebar_button("📊  Analytics", show_all)
sidebar_button("⚙  Settings", show_all)


# ---------- MAIN AREA ----------

main = tk.Frame(root, bg=BG)
main.pack(side="left", fill="both", expand=True)


header = tk.Frame(main, bg="#192029", height=80)
header.pack(fill="x", padx=20, pady=20)

tk.Label(
    header,
    text="▣  Scholars Hub Dashboard",
    font=("Arial", 24, "bold"),
    bg="#192029",
    fg=WHITE
).pack(side="left", padx=20, pady=20)

tk.Label(
    header,
    text="♟ Admin",
    font=("Arial", 12),
    bg="#192029",
    fg=WHITE
).pack(side="right", padx=20)


# ---------- SEARCH ----------

search_frame = tk.Frame(main, bg=BG)
search_frame.pack(fill="x", padx=25)

search_entry = tk.Entry(
    search_frame,
    font=("Arial", 12),
    width=40
)
search_entry.pack(side="left", ipady=8)

tk.Button(
    search_frame,
    text="🔍 Search",
    command=search_student,
    bg=BLUE,
    fg=WHITE,
    width=12
).pack(side="left", padx=10)

tk.Button(
    search_frame,
    text="View All",
    command=show_all,
    bg=BLUE,
    fg=WHITE,
    width=12
).pack(side="left")


# ---------- ACTION BUTTONS ----------

buttons = tk.Frame(main, bg=BG)
buttons.pack(fill="x", padx=25, pady=20)

tk.Button(
    buttons,
    text="＋ Add",
    command=add_student,
    bg=BLUE,
    fg=WHITE,
    width=14
).pack(side="left", padx=5)

tk.Button(
    buttons,
    text="✎ Update",
    command=update_student,
    bg=BLUE,
    fg=WHITE,
    width=14
).pack(side="left", padx=5)

tk.Button(
    buttons,
    text="▣ Delete",
    command=delete_student,
    bg=BLUE,
    fg=WHITE,
    width=14
).pack(side="left", padx=5)

tk.Button(
    buttons,
    text="▣ View",
    command=show_all,
    bg=BLUE,
    fg=WHITE,
    width=14
).pack(side="left", padx=5)


# ---------- STATISTICS ----------

stats = tk.Frame(main, bg=BG)
stats.pack(fill="x", padx=25, pady=5)


def create_card(parent, title):
    card = tk.Frame(parent, bg=CARD, width=180, height=85)
    card.pack(side="left", padx=8)
    card.pack_propagate(False)

    tk.Label(
        card,
        text=title,
        bg=CARD,
        fg=GRAY,
        font=("Arial", 11, "bold")
    ).pack(pady=(10, 0))

    label = tk.Label(
        card,
        text="0",
        bg=CARD,
        fg=LIGHT_BLUE,
        font=("Arial", 20, "bold")
    )
    label.pack()

    return label


total_label = create_card(stats, "Total Students")
course_label = create_card(stats, "Courses")
age_label = create_card(stats, "Average Age")


# ---------- TABLE ----------

table_frame = tk.Frame(main, bg=BG)
table_frame.pack(fill="both", expand=True, padx=25, pady=20)

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background="#202733",
    foreground=WHITE,
    rowheight=32,
    fieldbackground="#202733",
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background=LIGHT_BLUE,
    foreground=WHITE,
    font=("Arial", 10, "bold")
)

columns = ("Roll No", "Student Name", "Age", "Course")

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for column in columns:
    table.heading(column, text=column)
    table.column(column, anchor="center", width=180)

table.pack(fill="both", expand=True)


# ---------- START ----------

refresh_table()

root.mainloop()