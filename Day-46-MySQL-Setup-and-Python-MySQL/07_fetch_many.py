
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
    database=os.getenv("MYSQL_DATABASE")
)

cursor = connection.cursor()

cursor.execute("SELECT * FROM students")

records  = cursor.fetchmany(3)

for student in records:
    print(student)

# Consume remaining records
cursor.fetchall()

cursor.close()
connection.close()
print("Connection closed successfully!")