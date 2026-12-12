import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

# Connect to MySQL
connection = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST"),
    port=int(os.getenv("MYSQL_PORT")),
    user=os.getenv("MYSQL_USER"),
    password=os.getenv("MYSQL_PASSWORD"),
    database=os.getenv("MYSQL_DATABASE"),
)

cursor = connection.cursor()



# Select all student records
query = """ SELECT * FROM students; """

cursor.execute(query)

# Fetch all records
records = cursor.fetchall()

# Display records
print("\nAll Students:")
for student in records:
    print(student)

# 1. Display only student names.

query = """ SELECT name FROM students; """
cursor.execute(query)

records = cursor.fetchall()

print("\nAll Students:")
for name in records:
    print(name[0])

# 2. Display students whose age is 22.
query = """ select * from students where age = 22; """
cursor.execute(query)

records = cursor.fetchall()
print("\nAll Students:")
for student in records:
    print(student)

# 3. Display students who are learning JavaScript.

query = """ select * from students where course = 'JavaScript';"""
cursor.execute(query)

records = cursor.fetchall()
print("\nAll Students:")
for student in records:
    print(student)

# fetchone
query = "SELECT * FROM students ORDER BY id ASC"
cursor.execute(query)
student = cursor.fetchone()
print("First student:", student)
# Clear remaining records
cursor.fetchall()

# 5. Display first three students using fetchmany()

query = "SELECT * FROM students ORDER BY id ASC"

cursor.execute(query)

students = cursor.fetchmany(3)

print("\nFirst Three Students:")

for student in students:
    print(student)

# Clear remaining records
cursor.fetchall()

# close connection
cursor.close()
connection.close()
