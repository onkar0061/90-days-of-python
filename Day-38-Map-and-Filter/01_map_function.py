numbers = [10, 20, 30, 40, 50]


def add(num):
    return num + 5


result = list(map(add, numbers))
print(result)
