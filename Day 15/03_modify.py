numbers = (10, 20, 30, 40)
temp = list(numbers)
temp[2]= 99
numbers = tuple(temp)
print(numbers)
