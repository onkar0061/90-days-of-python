def calculate_average(*args):
    total = 0
    for num in args:
        total += num
    average = total / len(args)
    return average


print(calculate_average(10, 20, 30, 40))
