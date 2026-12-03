numbers = [12, 7, 24, 9, 15, 30, 41, 18]

even_numbers = []
odd_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)
        
print(f"Even Numbers: {even_numbers}")
print(f"Odd Numbers: {odd_numbers}")