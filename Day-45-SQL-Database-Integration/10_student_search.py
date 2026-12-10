import mysql.connector
import os
from dotenv import load_dotenv
# 1. Connect to MySQL
load_dotenv()

connection = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST"),
    port=int(os.getenv("MYSQL_PORT")),
    user=os.getenv("MYSQL_USER"),
    password=os.getenv("MYSQL_PASSWORD"),
    database=os.getenv("MYSQL_DATABASE")
)

# 2. Create cursor
cursor = connection.cursor()

# 3. Ask for student name
name = input("Enter Student Name: ")


# 4. Search student in database
cursor.execute("SELECT * FROM students WHERE Name = %s ", (name,))

# 5. Fetch one record
student = cursor.fetchone()

# 6. Check whether student exists
if student:
    print("Student Found!")
    print("ID:", student[0])
    print("Name:", student[1])
    print("Age:", student[2])
    print("Course:", student[3])

else:
    print("Student not found!")

# 7. Close connection
cursor.close()
connection.close()