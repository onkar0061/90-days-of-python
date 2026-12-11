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

# 2. Insert student records
query = """ INSERT INTO students (Name, Age , Course)
            VALUES (%s, %s, %s)
        """
students = [
    ("Onkar", 23, "Python"),
    ("Rahul", 22, "Java"),
    ("Amit", 24, "MySQL"),
    ("Priya", 21, "Data Science"),
]

cursor.executemany(query, students)

# Save changes
connection.commit()

print(cursor.rowcount, "records inserted successfully!")

cursor.close()
connection.close()
