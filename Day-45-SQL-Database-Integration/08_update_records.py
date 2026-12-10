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

cursor.execute("UPDATE students SET Course = %s WHERE name = %s",("Python", "Rahul"))
connection.commit()
print("Student Updated Successfully!")

cursor.execute("SELECT * FROM students WHERE name = 'Rahul'")

for row in cursor.fetchall():
    print(row) 
    
cursor.close()
connection.close()