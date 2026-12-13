import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

# 1. Connect to MySQL
connection = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST"),
    port=int(os.getenv("MYSQL_PORT")),
    user=os.getenv("MYSQL_USER"),
    password=os.getenv("MYSQL_PASSWORD"),
    database=os.getenv("MYSQL_DATABASE"),
)
if connection.is_connected():
    print("MySQL Connected Successfully!")

while True:

    print(""" ========== STUDENT MANAGEMENT SYSTEM ==========
            1. Add Student
            2. View All Students
            3. Update Student
            4. Delete Student
            5. Exit""")
    choice = int(input("Enter Your choice: "))
    if choice == 1:
        print("Add Student")
        name = input("Enter student Name: ")
        age = int(input("Enter Student Age: "))
        course = input("Enter student Course: ")
        query = """ INSERT INTO students (name, age, course) VALUES (%s, %s, %s); """
        values = (name, age, course)

        cursor = connection.cursor()
        cursor.execute(query, values)
        connection.commit()
        if cursor.rowcount > 0:
            print("Student added successfully!")
        else:
            print("Student Could not be added!")
        

        print("Student Added Successfully!")
        cursor.close()

    elif choice == 2:
        print("View all students")
        query = """SELECT * FROM students;"""
        cursor = connection.cursor()
        cursor.execute(query)
        students = cursor.fetchall()
        if students:
            for student in students:
                print(student)
        else:
            print("No Students Found!")

        cursor.close()

    elif choice == 3:
        print("Update student")
        student_id = int(input("Enter student ID: "))
        new_name = input("Enter New Name: ")
        new_age = int(input("Enter New Age: "))
        new_course = input("Enter New Course: ")

        query = (
            """ UPDATE students SET name = %s, age = %s, course = %s WHERE id = %s; """
        )
        values = (new_name, new_age, new_course, student_id)

        cursor = connection.cursor()
        cursor.execute(query, values)
        connection.commit()

        if cursor.rowcount > 0:
            print("Student Updated successfully!")
        else:
            print("Student ID not found!")
        cursor.close()
    elif choice == 4:
        print("Delete Student")
        student_id = int(input("Enter Student ID to delete: "))
        query = """ DELETE FROM students WHERE id = %s"""
        values = (student_id,)

        cursor = connection.cursor()
        cursor.execute(query, values)
        connection.commit()
        if cursor.rowcount > 0:
            print("Student deleted successfully!")
        else:
            print("Student ID not found")
        cursor.close()
    elif choice == 5:
        print("Thank you for using Student Management System!")
        connection.close()
        break
    else:
        print("Invalid choice! please try again.")
