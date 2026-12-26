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
    database=os.getenv("MYSQL_DATABASE"),
)
if connection.is_connected():
    print("MySQL connected successfully!")

cursor = connection.cursor()
query = """INSERT INTO students (ID, Name, Age, Course ) 
    VALUES (%s,%s,%s,%s)"""
values = (11, "Mohit", 24, "MySQL")
cursor.execute(query, values)
connection.commit()

print("Student Inserted Successfully!")

cursor.execute("SELECT * FROM students;")

records = cursor.fetchall()

for record in records:
    print(record)

query = """UPDATE students SET Course = %s WHERE ID = %s"""
values = ("Python", 11)
cursor.execute(query, values)
connection.commit()
print("Student Updated Successfully!")
cursor.execute("SELECT * FROM students WHERE ID= 11")
records = cursor.fetchall()
for record in records:
    print(record)


query = """DELETE FROM students WHERE ID= %s"""
values = (11,)
cursor.execute(query, values)
connection.commit()
print("Student Deleted Successfully!")

cursor.execute("SELECT * FROM students WHERE ID =11")
records = cursor.fetchall()
if records:
    print(records)
else:
    print("Student Not Found!")
cursor.close()
connection.close()
print("MySQL Connection Closed!")
