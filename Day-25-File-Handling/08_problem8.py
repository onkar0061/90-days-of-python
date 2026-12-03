
while True:
    print("\n===== STUDENT RECORD MANAGER =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Option 1: Add Student
    if choice == "1":
        student_name = input("Enter student name: ")
        student_age = input("Enter student age: ")
        student_marks = input("Enter student marks: ")

        with open("students.txt", "a") as file:
            file.write(
                f"Name: {student_name}\n"
                f"Age: {student_age}\n"
                f"Marks: {student_marks}\n"
                f"--------------------\n"
            )

        print("Student added successfully!")

    # Option 2: View Students
    elif choice == "2":
        try:
            with open("students.txt", "r") as file:
                content = file.read()

                if content:
                    print("\n===== ALL STUDENTS =====")
                    print(content)
                else:
                    print("No student records found!")

        except FileNotFoundError:
            print("No student records found!")

    # Option 3: Search Student
    elif choice == "3":
        search_name = input("Enter student name to search: ")

        try:
            with open("students.txt", "r") as file:
                content = file.read()

                if search_name.lower() in content.lower():
                    print("Student Found!")
                else:
                    print("Student not Found!")

        except FileNotFoundError:
            print("No student records found!")

    # Option 4: Exit
    elif choice == "4":
        print("Thank you for using Student Record Manager!")
        break

    else:
        print("Invalid choice! Try again.")
