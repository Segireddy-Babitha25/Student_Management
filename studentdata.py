students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = float(input("Enter marks: "))
    students.append({"name": name, "roll": roll, "marks": marks})
    print("Student added successfully!")

def view_students():
    if not students:
        print("No students available.")
        return

    print("\n----- Student List -----")
    for s in students:
        print(f"Name: {s['name']}, Roll: {s['roll']}, Marks: {s['marks']}")

def search_student():
    roll = input("Enter roll number to search: ")
    for s in students:
        if s["roll"] == roll:
            print(f"Found: {s['name']} | Marks: {s['marks']}")
            return
    print("Student not found.")

def update_marks():
    roll = input("Enter roll number to update marks: ")
    for s in students:
        if s["roll"] == roll:
            new_marks = float(input("Enter new marks: "))
            s["marks"] = new_marks
            print("Marks updated!")
            return
    print("Student not found.")

def delete_student():
    roll = input("Enter roll number to delete: ")
    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Student deleted!")
            return
    print("Student not found.")

def menu():
    print("\n==== Student Management System ====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Exit")

# Main program loop
while True:
    menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_marks()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
