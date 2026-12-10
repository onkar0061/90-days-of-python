# Day 45 – SQL and Database Integration

## Overview
Today I learned how to connect Python with a MySQL database and perform database operations using Python.

## Topics Covered

1. Introduction to Database Integration
2. Python vs Database
3. CRUD Operations
4. MySQL Database Connection using Python
5. Creating a Cursor
6. Executing SQL Queries using Python
7. Fetching Records using `fetchall()` and `fetchone()`
8. Inserting Records using Python
9. Updating Records using Python
10. Deleting Records using Python
11. Searching Students using User Input

## Technologies Used

- Python 3
- MySQL
- MySQL Connector/Python
- python-dotenv
- VS Code

## Project Structure

```text
Day-45-SQL-Database-Integration/
│
├── 01_database_connection.py
├── 02_python_vs_database.py
├── 03_crud_operation.py
├── 04_database_connection.py
├── 05_execute_sql.py
├── 06_fetch_records.py
├── 07_insert_records.py
├── 08_update_records.py
├── 09_delete_records.py
├── 10_student_search.py
└── README.md
```

## CRUD Operations

| Operation | SQL Command | Purpose |
|---|---|---|
| Create | INSERT | Add new records |
| Read | SELECT | Retrieve records |
| Update | UPDATE | Modify existing records |
| Delete | DELETE | Remove records |

## Mini Project – Student Search

Created a Python program that:
- Accepts a student name from the user.
- Searches for the student in the MySQL database.
- Displays student ID, name, age and course.
- Displays a message if the student is not found.

## Database Security

- Used environment variables to store database credentials.
- Used a `.env` file for sensitive information.
- Added `.env` to `.gitignore` to prevent uploading credentials to GitHub.

## What I Learned

I learned how to integrate Python with MySQL, execute SQL queries, manage database records and build a simple student search application.

**Status:** Day 45 Completed
