numbers = [10, 20, 30, 40, 50]
target = 30
for index , num in enumerate(numbers):
    if num == target:
        print(f"Element found at index {index}")
        break
else:
    print("Number not Found")