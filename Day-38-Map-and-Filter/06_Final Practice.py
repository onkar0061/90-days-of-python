numbers = [12, 5, 18, 25, 30, 7, 40, 15, 50, 9]
greater_numbers = list(filter(lambda x: x >= 15, numbers))
result = list(map(lambda x: x * 2, greater_numbers))
print(result)
