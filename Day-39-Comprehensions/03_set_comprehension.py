# 1 Set Comprehension
numbers = [1, 2, 2, 3, 3, 4, 5, 5, 6, 7, 7, 8, 9, 10]
unique_numbers = {num for num in numbers}
print(unique_numbers)

# 2 Set Comprehension with Conditions (if)
numbers = range(1, 21)
result = {num for num in numbers if num % 3 == 0}
print(result)
