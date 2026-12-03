python = int(input("Enter Marks for Python: "))
sql = int(input("Enter marks for SQL: "))
maths = int(input("Enter marks for Maths:  "))
marks = python + sql + maths
percentage = marks / 3

if percentage >= 35:
    print("The student is pass")

else:
    print("The student is failed")

print(
    f"The marks of student in  Python: {python}, in sql: {sql}, and in maths: {maths} "
)
print("Total marks: ", marks)
print(f"Percentage are:", percentage)
