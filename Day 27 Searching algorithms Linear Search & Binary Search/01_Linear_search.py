numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
target = int(input("Enter Number to search: "))
for num in numbers:
    if num == target:
        print("Number Found!")
        break
else:
    print("Number Not Found!")
# Time Complexity
# Case	Complexity	Speed
# Best	    O(1)	Fastest
# Average	O(n)	Medium
# Worst	    O(n)	Slowest