a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))
try:
    result = a / b
except ZeroDivisionError:
    print("Cannot divide by zero!")
else:
    print(result)
