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

student_id = int(input("Enter student ID: "))
new_name = input("Enter New Name: ")
new_age = int(input("Enter New Age: "))
new_course = input("Enter New Course: ")
query = """ UPDATE students SET name= %s, age = %s , course = %s 
            WHERE id = %s;"""

values = (new_name, new_age, new_course, student_id)
cursor.execute(query, values)
connection.commit()
if cursor.rowcount > 0:
    print("Student updated successfully!")
else:
    print("Student id not found!")

cursor.close()
connection.close()
