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

cursor  = connection.cursor()
cursor.execute("DELETE FROM students where id = %s LIMIT 1", (6,))
connection.commit()

cursor.execute("SELECT * FROM students")
print("One student record deleted successfully!")
for row in cursor.fetchall():
    print(row)
    
cursor.close()
connection.close()

