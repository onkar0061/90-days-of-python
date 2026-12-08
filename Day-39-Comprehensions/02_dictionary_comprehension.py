#1 Dictionary Comprehension
numbers = range(1, 11)
squares = {num: num * num for num in numbers}
print(squares)

# 2 Dictionary Comprehension with Conditions (if)
numbers = range(1,21)
result = {num: num**3 for num in numbers if num > 10}
print(result)