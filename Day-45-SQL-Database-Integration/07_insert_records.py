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

cursor = connection.cursor()

query = """ INSERT INTO students (ID, Name, Age, Course ) 
    VALUES (6,'Rahul', 24, 'MySQL')
"""
cursor.execute(query)

connection.commit()

cursor.execute("SELECT * FROM students")

records = cursor.fetchall()

for row in records:
    print(row)

print("Student Inserted Successfully!")

cursor.close()
connection.close()
