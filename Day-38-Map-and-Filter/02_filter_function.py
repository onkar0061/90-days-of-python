numbers = [10, 20, 30, 40, 50, 15, 25]


def gretest(num):
    if num > 25:
        return num


result = list(filter(gretest, numbers))
print(result)
