numbers = [34, 12, 56, 7, 91, 3, 28]
smallest = numbers[0]
for num in numbers :
    if num < smallest :
        smallest = num
        
print(f"smallest number is: {smallest}")