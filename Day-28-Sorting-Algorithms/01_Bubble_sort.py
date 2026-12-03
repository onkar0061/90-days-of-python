numbers = [45, 12, 78, 23, 9, 56]

for i in range(len(numbers)):
    for j in range(0, len(numbers) - i - 1):
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = (numbers[j + 1],numbers[j],)  # swap the numbers  j+ 1 next element
print(numbers)
