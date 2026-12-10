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
cursor.execute("SELECT * FROM students WHERE age > 21")
records = cursor.fetchall()
for row in records:
    print("ID:", row[0])
    print("Name:", row[1])
    print("Age:", row[2])
    print("Course:", row[3])
    print("----------------")

cursor.close()
connection.close()
