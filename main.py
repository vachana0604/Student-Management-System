students = []
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")
    if choice == "1":
        name = input("Enter student name: ")
        usn = input("Enter student USN: ")
        branch = input("Enter branch: ")
        student = {
            "Name": name,
            "USN": usn,
            "Branch": branch
        }
        students.append(student)
        print("Student added successfully!")
    elif choice == "2":
        if len(students) == 0:
            print("No student records found.")
        else:
            print("\nStudent Records")
            for student in students:
                print("--------------------------")
                print("Name   :", student["Name"])
                print("USN    :", student["USN"])
                print("Branch :", student["Branch"])
    elif choice == "3":
        search = input("Enter student name to search: ")
        found = False
        for student in students:
            if student["Name"].lower() == search.lower():
                print("\nStudent Found")
                print("Name   :", student["Name"])
                print("USN    :", student["USN"])
                print("Branch :", student["Branch"])
                found = True
                break
        if not found:
            print("Student not found.")
    elif choice == "4":
        delete = input("Enter student name to delete: ")
        found = False
        for student in students:
            if student["Name"].lower() == delete.lower():
                students.remove(student)
                print("Student deleted successfully!")
                found = True
                break
        if not found:
            print("Student not found.")
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Please enter(Invalid choice. Please enter a number between 1 and 5.)")