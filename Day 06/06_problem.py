numbers = [10, 20, 10, 30, 20, 40, 30, 50]
unique_Numbers = []
for num in numbers:
    if num not in unique_Numbers:
        unique_Numbers.append(num)
        
print(unique_Numbers)