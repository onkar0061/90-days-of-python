# Day 47 – MySQL CRUD: INSERT and SELECT from Python

## Topics Covered

- Connecting Python to MySQL using `mysql.connector`
- Loading database credentials using `python-dotenv`
- Inserting one or multiple records
- Using parameterized SQL queries (`%s`)
- Using `executemany()`
- Saving changes using `commit()`
- Selecting all records using `SELECT`
- Selecting specific columns
- Filtering records using `WHERE`
- Sorting records using `ORDER BY`
- Retrieving records using `fetchone()`, `fetchmany()`, and `fetchall()`
- Understanding MySQL `AUTO_INCREMENT`

## Files

- `01_insert_student.py` – Inserts multiple student records.
- `02_select_students.py` – Retrieves and displays student records.

## Database

- Database: MySQL (Filess.io)
- Table: `students`
- Primary key: `id` (AUTO_INCREMENT)

## Learning Outcome

Learned how to insert and retrieve MySQL records using Python's `mysql.connector` module.
