# 1. List Comprehension
list = range(1,11)
cube = [num **3 for num in list]
print(cube)

print("List Comprehension with Conditions")
# 2. List Comprehension with Conditions

numbers = range(1,21)
even_numbers = [num for num in numbers if num % 2 ==0]
print(even_numbers)

print("Dictionary Comprehension")

# 3. Dictionary Comprehension

students = ["Onkar", "Rahul", "Amit", "Priya"]
result = {student : len(student) for student in students }
print(result)

print("Dictionary Comprehension with Conditions")

# Dictionary Comprehension with Conditions

marks = {
    "Onkar": 85,
    "Rahul": 35,
    "Amit": 75,
    "Priya": 90
}

result = { name: mark for name , mark in marks.items()  if mark >= 80 }
print(result)
