# Practice Question
students =[
    {"id": 1, "Name": "Onkar", "Age": 23, "course": "Python"},
    {"id": 2, "Name": "Rahul", "Age": 22, "course": "Java"},
    {"id": 3, "Name": "Amit", "Age": 24, "course": "SQL"}
]
# 1. Print all student names
print("All Students:")
for student in students:
    print(student)
    print(student["Name"])

# 2. Students older than 22
print("\nStudents Older than 22:")
for student in students:
    if student["Age"] > 22:
        print(student["Name"])
        
# 3. Count students
        
print("\nTotal Students:",len(students))
    
# 4. Students studying Python
print("\nPython Students:")
for student in students:
    if student["course"] == "Python":
        print(student["Name"])