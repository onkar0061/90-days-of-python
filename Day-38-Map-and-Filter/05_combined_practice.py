numbers = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
greater_numbers = list(filter(lambda x: x > 20, numbers))
result = list(map(lambda x: x * 3, greater_numbers))
print(result)
