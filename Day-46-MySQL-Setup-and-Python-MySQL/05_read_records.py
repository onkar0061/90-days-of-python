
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

# 2. Execute SELECT query
cursor.execute("SELECT * FROM students")

# 3. Fetch all records
records = cursor.fetchall()

# 4. Display records
print("All Student Records:")

for student in records:
    print(student)

cursor.close()
connection.close()
