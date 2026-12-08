# 1 List Comprehension
numbers = range(1,16)
squares = [ num * num for num in numbers]
print(squares)

# 2 List Comprehension with condition
numbers = [10, 15, 20, 25, 30, 35, 40, 45]
result =[num for num in numbers if num % 5 ==0 and num > 20]
print(result)

# 3 Dictionary Comprehension
numbers = range(1,11)
result ={num: num**3 for num in numbers}
print(result)

# 4 Set Comprehension
numbers = [2, 4, 2, 6, 8, 4, 10, 12, 8, 14]
unique_numbers ={num for num in numbers if num > 5 and num %2 == 0}
print(unique_numbers)

# 5 Nested Comprehension
letters = ["A", "B", "C"]
numbers = [1, 2, 3]

pairs = [(letter, number)for letter in letters for number in numbers]

print(pairs)