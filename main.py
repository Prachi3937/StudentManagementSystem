import json
from student import Student

students = []

def save_students():
    data = []

    for student in students:
        data.append({
            "roll_no": student.roll_no,
            "name": student.name,
            "age": student.age,
            "course": student.course
        })

    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Students saved successfully!")
    
def load_students():
    try:
        with open("students.json", "r") as file:
            data = json.load(file)

        for item in data:
            student = Student(
                item["roll_no"],
                item["name"],
                item["age"],
                item["course"]
            )
            students.append(student)

    except FileNotFoundError:
        pass


def add_student():
   
    try:
        roll_no = int(input("Enter Roll No: "))
    except ValueError:
        print("Invalid Roll No. Please enter a number.")
        return
    
    for student in students:
        if student.roll_no == roll_no:
            print("Roll No already exists!")
            return
        
    name = input("Enter Name: ")
    try:
        age = int(input("Enter Age: "))
    except ValueError:
       print("Invalid Age. Please enter a number.")
       return
    course = input("Enter Course: ")

    student = Student(roll_no, name, age, course)
    students.append(student)
    save_students()

    print("Student added successfully!")


def view_students():
    if not students:
        print("No students found.")
        return

    print("\n--- Student Records ---")

    for student in students:
        print("Roll No:", student.roll_no)
        print("Name:", student.name)
        print("Age:", student.age)
        print("Course:", student.course)
        print("----------------------")
        
def search_student():
    roll_no = int(input("Enter Roll No to search: "))

    for student in students:
        if student.roll_no == roll_no:
            print("\nStudent Found!")
            print("Roll No:", student.roll_no)
            print("Name:", student.name)
            print("Age:", student.age)
            print("Course:", student.course)
            return

    print("Student not found.")

def update_student():
    roll_no = int(input("Enter Roll No to update: "))

    for student in students:
        if student.roll_no == roll_no:
            print("Student found. Enter new details.")

            student.name = input("Enter new Name: ")
            student.age = int(input("Enter new Age: "))
            student.course = input("Enter new Course: ")
            
            save_students()
            print("Student updated successfully!")
            return

    print("Student not found.")    
    
def delete_student():
    roll_no = int(input("Enter Roll No to delete: "))

    for student in students:
        if student.roll_no == roll_no:
            students.remove(student)
            save_students()
            print("Student deleted successfully!")
            return

    print("Student not found.")
1
load_students()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Please try again.")
