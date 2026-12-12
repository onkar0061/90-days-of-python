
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

cursor = connection.cursor()

# 2. Insert multiple students using executemany()

query = """
INSERT INTO students (name, age, course)
VALUES (%s, %s, %s)
"""

students = [
    ("Neha", 22, "Python"),
    ("Akash", 23, "MySQL"),
    ("Pooja", 21, "Java"),
    ("Nitin", 24, "CSS"),
    ("Antra", 23, "C++")
]

cursor.executemany(query, students)

# Save changes
connection.commit()

print(cursor.rowcount, "students inserted successfully!")


# 3. Select all student records

query = "SELECT * FROM students"
cursor.execute(query)

records = cursor.fetchall()

print("\nAll Students:")
for student in records:
    print(student)


# 4. Display only student names

query = "SELECT name FROM students"
cursor.execute(query)

records = cursor.fetchall()

print("\nAll Student Names:")
for name in records:
    print(name[0])


# 5. Display students whose age is 22

query = "SELECT * FROM students WHERE age = %s"
cursor.execute(query, (22,))

records = cursor.fetchall()

print("\nStudents Aged 22:")
for student in records:
    print(student)


# 6. Display students learning JavaScript

query = "SELECT * FROM students WHERE course = %s"
cursor.execute(query, ("JavaScript",))

records = cursor.fetchall()

print("\nStudents Learning JavaScript:")
for student in records:
    print(student)


# 7. Display the first student using fetchone()

query = "SELECT * FROM students ORDER BY id ASC"
cursor.execute(query)

student = cursor.fetchone()

print("\nFirst Student:", student)

# Consume remaining records
cursor.fetchall()


# 8. Display the first three students using fetchmany()

query = "SELECT * FROM students ORDER BY id ASC"
cursor.execute(query)

students = cursor.fetchmany(3)

print("\nFirst Three Students:")
for student in students:
    print(student)

# Consume remaining records
cursor.fetchall()


# 9. Close cursor and connection

cursor.close()
connection.close()

print("\nMySQL connection closed successfully!")
