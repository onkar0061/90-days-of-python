import json


def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


def load_students():
    try:
        with open("students.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


students = load_students()
while True:
    print("===== STUDENT MANAGEMENT SYSTEM =====")
    print("\n1.Add student")
    print("\n2.View student")
    print("\n3.update student")
    print("\n4.Search student")
    print("\n5.Delete student")
    print("\n6.Exit student")
    try:
        choice = int(input("Enter Your Choice: "))
    except ValueError:
        print("Please enter a valid number!")
        continue
    if choice < 1 or choice > 6:
        print("Please select a choice between 1 and 6!")
        continue

    if choice == 1:

        print("Add student selected: ")
        student_name = input("Enter Student Name: ").strip()
        if not student_name.strip():
            print("Student name cannot be empty!")
            continue
        try:
            student_age = int(input("Enter student age: "))
        except ValueError:
            print("Please enter a valid age!")

            continue
        if student_age <= 0:
            print("Age must be greater than zero!")
            continue

        try:
            student_roll_no = int(input("Enter student roll no: "))
        except ValueError:
            print("Please Enter a valid Roll no!")
            continue
        try:
            student_marks = float(input("Enter student marks: "))
        except ValueError:
            print("Please Enter valid marks!")
            continue
        if student_marks < 0 or student_marks > 100:
            print("Marks must be between 0 and 100!")
            continue

        found = False
        for student in students:
            if student["roll_no"] == student_roll_no:
                found = True
                break
        if not found:
            student = {
                "name": student_name,
                "age": student_age,
                "roll_no": student_roll_no,
                "marks": student_marks,
            }
            students.append(student)
            save_students()
            print("Student Added successfully!")
        else:
            print("Roll number already exists")

    elif choice == 2:
        print("View student selected: ")
        if not students:
            print("No students found.")
        else:
            for student in students:
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Roll No:", student["roll_no"])
                print("Marks:", student["marks"])
                print("-------------------")

    elif choice == 3:
        print("Update student selected: ")
        found = False
        try:
            update_roll = int(input("Enter student roll number to update: "))
        except ValueError:
            print("Enter valid number!")
            continue
        valid = True
        for student in students:
            if update_roll == student["roll_no"]:
                print("Student Found!")

                new_name = input("Enter new name: ").strip()
                if not new_name.strip():
                    print("Student name cannot be empty!")
                    valid = False
                    break

                try:
                    new_age = int(input("Enter new age: "))
                except ValueError:
                    print("Please Enter valid age!")
                    valid = False
                    break
                if new_age <= 0:
                    print("Age must be greater than zero!")
                    valid = False
                    break
                try:
                    new_marks = float(input("Enter New marks: "))
                except ValueError:
                    print("Please Enter valid marks!")
                    valid = False
                    break
                if new_marks < 0 or new_marks > 100:
                    print("Marks must be between 0 and 100!")
                    valid = False
                    break

                if valid:
                    student.update(
                        {"name": new_name, "age": new_age, "marks": new_marks}
                    )
                    save_students()
                    print("Student updated succesfully!")

                    found = True
                    break
        if not valid:
            print("Update cancelled due to invalid input!")

        if not found and valid:
            print("Student not found!")

    elif choice == 4:
        print("Search student selected: ")
        try:
            search_roll = int(input("Enter student roll no to search: "))
        except ValueError:

            print("Please Enter valid roll number!")
            continue
        found = False
        for student in students:
            if search_roll == student["roll_no"]:
                print(student)
                found = True
                break
        if not found:
            print("Student not found!")

    elif choice == 5:
        try:
            delete_roll = int(input("Enter student roll number to delete: "))
        except ValueError:
            print("Please enter valid roll number")
            continue
        found = False
        print("Delete student Selected: ")
        for student in students:
            if delete_roll == student["roll_no"]:
                students.remove(student)
                found = True
                break
        if not found:
            print("Student Not found!")
        else:
            print("Student Deleted Succesfully!")
            save_students()

    elif choice == 6:
        print("Exiting program: ")
        break
