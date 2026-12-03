students = {
    "Onkar": 85,
    "Rahul": 92,
    "Amit": 58,
    "Priya": 95,
    "Sneha": 62,
    "Rohit": 45
}
total = 0 
average = 0
for name , marks in students.items():
    total = total + marks
average = total / len(students)
print(average)