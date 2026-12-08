# 1 List comprehensions
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
cube = [num**3 for num in numbers]
print(cube)

# 2 List Comprehension with Conditions (if)
numbers = range(1, 21)
result = [num for num in numbers if num > 10]
print(result)

# 3 List Comprehension with if-else
numbers = range(1, 16)
result = [num * num if num % 2 == 0 else num**3 for num in numbers]
print(result)
