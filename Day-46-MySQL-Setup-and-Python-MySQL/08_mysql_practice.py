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

# Exercise 1: Display student names only
print("\n1. Student Names:")
cursor.execute("SELECT name from students;")
records = cursor.fetchall()

for student in records:
    print(student)

# Exercise 2: Display students older than 22

print("\n2. Students older than 22:")

cursor.execute("SELECT * FROM students WHERE age > 22")
records = cursor.fetchall()

for student in records:
    print(student)

# Exercise 3: Display students studying Python

print("\n3. students studying Python")

cursor.execute("SELECT * FROM students WHERE course = 'Python' ")
records = cursor.fetchall()

for student in records:
    print(student)

# Close connection
cursor.close()
connection.close()
