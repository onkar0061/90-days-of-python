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

query = """ DELETE FROM students WHERE id = %s; """
value = (3,)
cursor.execute(query,value)

connection.commit()

if cursor.rowcount > 0:
    print("Student record deleted successfully!")
else: 
    print("Student ID not found!")

cursor.close()
connection.close()