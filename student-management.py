students = [
    {"id": "S101", "name": "Ravi Kumar", "age": 20, "course": "B.Tech"},
    {"id": "S102", "name": "Anita Sharma", "age": 22, "course": "MBA"},
    {"id": "S103", "name": "Vikram Singh", "age": 19, "course": "B.Sc"},
    {"id": "S104", "name": "Priya Mehta", "age": 21, "course": "BCA"}
]

def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    course = input("Enter Student Course: ")

    student = {
        "id": sid,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
    print("Student added successfully!")

def display_students():
    print("\n--- Student List ---")
    for student in students:
        print(f"ID: {student['id']}, Name: {student['name']}, Age: {student['age']}, Course: {student['course']}")

def update_student():
    sid = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == sid:

            name = input("Enter new name: ")
            age = input("Enter new age: ")
            course = input("Enter new course: ")

            if name:
                student["name"] = name

            if age:
                student["age"] = int(age)

            if course:
                student["course"] = course

            print("Student updated successfully!")
            return

    print("Student not found!")

def delete_student():
    sid = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == sid:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")

while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Exiting Student Management System")
        break

    else:
        print("Invalid choice!")