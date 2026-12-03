numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]
target = 70

low = 0
high = len(numbers) - 1

while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == target:
        print("Number Found!")
        break
    else:
        if numbers[mid] < target:  # go right side
            low = mid + 1

        else:
            high = mid - 1  # go left side
else:
    print("Number not found")
