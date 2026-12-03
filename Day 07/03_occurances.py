numbers = [1, 2, 2, 3, 1, 2, 4, 3]
unique_Numbers = []
for num in numbers:
    if num not in unique_Numbers:
        unique_Numbers.append(num)
        cn = numbers.count(num)
        print(f"{num} apperas {cn} times")        