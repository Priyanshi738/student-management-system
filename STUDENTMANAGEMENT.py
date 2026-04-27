students = []

def add_student():
    name = input("Enter name: ")
    age = input("Enter age: ")
    course = input("Enter course: ")

    students.append({"name": name, "age": age, "course": course})
    print("Student Added")

def view_students():
    if not students:
        print("No records found")
    else:
        for i, s in enumerate(students, start=1):
            print(i, s)

def update_student():
    view_students()
    index = int(input("Enter student number: ")) - 1

    if 0 <= index < len(students):
        students[index]["name"] = input("Enter new name: ")
        print("Updated")
    else:
        print("Invalid choice")

def delete_student():
    view_students()
    index = int(input("Enter student number: ")) - 1

    if 0 <= index < len(students):
        students.pop(index)
        print("Deleted")
    else:
        print("Invalid choice")

while True:
    print("\n1.Add\n2.View\n3.Update\n4.Delete\n5.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice")