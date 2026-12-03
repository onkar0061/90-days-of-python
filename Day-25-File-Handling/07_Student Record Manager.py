student_name = input("Enter the student name: ")
student_age = input("Enter the student age: ")
student_marks = input("Enter the student marks: ")
with open("students.txt", "a") as file:
    file.write(
        f"Name: {student_name}\n"
        f"Age: {student_age}\n"
        f"Marks: {student_marks}\n"
        f"--------------------\n"
    )
with open("students.txt", "r") as file:
    read = file.read()
    print(read, end="")