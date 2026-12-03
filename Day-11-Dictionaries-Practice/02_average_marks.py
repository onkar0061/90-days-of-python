students = {
    "Onkar": 85,
    "Rahul": 92,
    "Amit": 78,
    "Priya": 95
}
total = 0
for score in students.values():
    total = total + score
average = total/ len(students)
print(average)