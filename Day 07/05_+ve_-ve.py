numbers = [10, -5, 0, 8, -2, 15, -7]

positive_numbers = []
negative_numbers = []

for num in numbers:
    if num > 0:
        positive_numbers.append(num)
    elif num < 0:
        negative_numbers.append(num)
    else:
        print("ignore")
print(positive_numbers)
print(negative_numbers)
