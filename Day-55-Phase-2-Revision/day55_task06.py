# Topic: List, Dictionary and Set Comprehensions (Day 39)

# Exercise 1 – List comprehension
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = [num for num in numbers if num % 2 == 0]
print("Even Numbers:", even_numbers)

# Exercise 2 – Dictionary comprehension
numbers = [1, 2, 3, 4, 5]
squares = {num: num * num for num in numbers}
print("Squares:", squares)

# Exercise 3 – Set comprehension
numbers = [1, 2, 2, 3, 3, 4, 5, 5]
squares = {num * num for num in numbers}
print("Square Set:", squares)
