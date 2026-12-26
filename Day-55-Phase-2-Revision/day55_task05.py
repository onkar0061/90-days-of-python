# Topic: map() and filter() (Day 38)
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
square = list(map(lambda x: x * x, numbers))
print("Squares:", square)

even = list(filter(lambda x: x % 2 == 0, numbers))
print("Even Numbers:", even)

greater = list(filter(lambda x: x > 5, numbers))
print("Numbers Greater Than 5:", greater)
