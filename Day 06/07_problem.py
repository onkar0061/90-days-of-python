numbers = [15, 8, 22, 4, 8, 12, 4, 19]
smallest = float('inf')
second_smallest = float('inf')
for num in numbers :
    if num < smallest :
        second_smallest = smallest
        smallest = num
    elif num < second_smallest and num > smallest :
        second_smallest = num
        
print(second_smallest)