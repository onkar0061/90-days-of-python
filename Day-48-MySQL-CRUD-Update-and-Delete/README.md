# Day 48 – MySQL CRUD: UPDATE, DELETE & Parameterized Queries

## Topics Covered

1. UPDATE records in MySQL using Python.
2. DELETE records from MySQL using Python.
3. Parameterized queries using `%s`.
4. SQL injection prevention.
5. Using `connection.commit()`.
6. Checking affected records using `cursor.rowcount`.
7. Managing MySQL connections using Python.

## Practice Files

| File Name                         | Description                                               |
| --------------------------------- | --------------------------------------------------------- |
| `01_update_student.py`            | Update student records                                    |
| `02_delete_student.py`            | Delete student records                                    |
| `03_parameterized_queries.py`     | Update records using user input and parameterized queries |
| `04_student_management_system.py` | Complete Student Management System                        |

## Mini Project – Student Management System

Built a menu-driven application using Python and MySQL.

### Features

1. Add Student – Insert new student records.
2. View All Students – Display all student records.
3. Update Student – Update student name, age and course.
4. Delete Student – Delete student records using student ID.
5. Exit – Close the application and MySQL connection.

## Technologies Used

- Python
- MySQL
- MySQL Connector (`mysql.connector`)
- python-dotenv
- Filess.io (MySQL Hosting)

## Database Table

**Table Name:** `students`

| Column | Data Type    |
| ------ | ------------ |
| id     | INT          |
| name   | VARCHAR(100) |
| age    | INT          |
| course | VARCHAR(50)  |

## Important Concepts Learned

- `UPDATE` SQL statement
- `DELETE` SQL statement
- `INSERT` and `SELECT`
- Parameterized queries using `%s`
- `cursor.execute()`
- `cursor.fetchall()`
- `cursor.rowcount`
- `connection.commit()`
- `cursor.close()`
- `connection.close()`

## Learning Outcome

Successfully learned how to perform complete CRUD operations using Python and MySQL.

Built a Student Management System with parameterized queries and practiced safe database operations.

**Goal:** Python Developer 🚀
