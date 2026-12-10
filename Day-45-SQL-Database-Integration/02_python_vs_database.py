# Day 45 - Python vs Database

# Python stores data using variables and collections.

students = [
    {"id": 1, "name": "Onkar", "age": 23, "course": "Python"},
    {"id": 2, "name": "Arpita", "age": 21, "course": "Java"}
]

print("Student Records in Python:")

for student in students:
    print(student)

# Database stores data in tables.
# Example: students table
#
# id | name   | age | course
# 1  | Onkar  | 23  | Python
# 2  | Arpita | 21  | Java

# Python collections are useful for temporary data.
# Databases are useful for storing and managing
# structured data persistently.