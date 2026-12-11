# Day 46 – MySQL Setup and Python MySQL

## Overview

Today I learned how to connect Python with a remote MySQL database using MySQL Connector and Filess.io.

## Topics Covered

- Installing mysql-connector-python
- Connecting Python to Filess.io MySQL
- Loading database credentials using python-dotenv
- Creating a MySQL table using Python
- Inserting multiple records using executemany()
- Saving changes using commit()
- Retrieving records using fetchone(), fetchmany(), and fetchall()
- Executing SQL SELECT queries
- Filtering records using WHERE
- Limiting records using LIMIT
- Closing database connections properly

## Files

1. `01_mysql_connection.py` – Connect Python to MySQL.
2. `02_create_database.py` – Connect to the existing database.
3. `03_create_table.py` – Create students table.
4. `04_insert_records.py` – Insert student records.
5. `05_read_records.py` – Retrieve all student records.
6. `06_fetch_one.py` – Retrieve one record.
7. `07_fetch_many.py` – Retrieve multiple records.
8. `08_mysql_practice.py` – Practice SELECT queries.

## Technologies Used

- Python
- MySQL 8
- Filess.io
- mysql-connector-python
- python-dotenv

## Database

Database: `onkar_sql_practice_soapsides`

Table: `students`

## Important Security Note

Database credentials are stored in a `.env` file and excluded from GitHub using `.gitignore`.

## Learning Outcome

Successfully connected Python to a remote MySQL database, created a table, inserted records, and retrieved data using Python.

**Goal:** Python Developer
