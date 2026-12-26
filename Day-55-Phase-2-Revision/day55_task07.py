
# Topic: Functions, Comprehensions and File Handling (Day 40)

students = {
    "Onkar": [85, 90, 75],
    "Rahul": [35, 45, 50],
    "Amit": [75, 80, 85]
}

# Step 1 – Extract all marks using nested list comprehension
marks = [mark for student_marks in students.values() for mark in student_marks]
print("All Marks:", marks)

# Step 2 – Calculate average marks
def calculate_average(marks):
    total = sum(marks)
    count = len(marks)
    return total / count

average = calculate_average(marks)
print("Average Marks:", average)

# Step 3 – Find passing students using list comprehension
passing_students = [
    name for name, student_marks in students.items()
    if sum(student_marks) / len(student_marks) >= 50
]
print("Passing Students:", passing_students)

# Step 4 – Create dictionary using dictionary comprehension
student_records = {
    name: student_marks for name, student_marks in students.items()
}
print("Student Records:", student_records)

# Step 5 – Save results to a file
with open("student_results.txt", "w") as file:
    file.write(f"Student Records: {student_records}\n")
    file.write(f"Passing Students: {passing_students}\n")
    file.write(f"Average Marks: {average}\n")

print("Results Saved Successfully")

# Step 6 – Read saved results
with open("student_results.txt", "r") as file:
    content = file.read()
    print("\nSaved File Contents:")
    print(content)
