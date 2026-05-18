students = [
    {"id": "S101", "name": "Ravi Kumar", "age": 20, "course": "B.Tech"},
    {"id": "S102", "name": "Anita Sharma", "age": 22, "course": "MBA"}
]

def add_marks():
    sid = input("Enter Student ID to add marks: ")

    for student in students:

        if student["id"] == sid:

            marks = {
                "Math": int(input("Enter marks for Math: ")),
                "Science": int(input("Enter marks for Science: ")),
                "English": int(input("Enter marks for English: ")),
                "Computer": int(input("Enter marks for Computer: ")),
                "History": int(input("Enter marks for History: "))
            }

            student["marks"] = marks

            print("Marks added successfully!")
            return

    print("Student not found!")

add_marks()

print("\nStudent Records:\n")

for student in students:
    print(student)e