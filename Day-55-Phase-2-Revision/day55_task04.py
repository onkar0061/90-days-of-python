# Topic: Lambda Functions and Sorting (Day 37)
numbers = [45, 12, 89, 23, 67, 10]
ascending_order = sorted(numbers)
print("Ascending Order:",ascending_order)

descending_order = sorted(numbers, reverse= True)
print("Descending Order:", descending_order)

students = [
    ("Onkar", 85),
    ("Rahul", 72),
    ("Amit", 91),
    ("Sneha", 78)
]
sort_marks  = sorted(students, key=lambda student:student[1])
print("Students sorted by marks:",sort_marks)