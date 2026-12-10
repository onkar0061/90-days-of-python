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
cursor.execute("SHOW TABLES")
tables = cursor.fetchall()

for table in tables:
    print(table)
    
cursor.close()
connection.close()
