try:
    a = int(input("Enter number a: "))
    b = int(input("Enter number b: "))
    result = a / b
    print("Result: ", result)
except ZeroDivisionError:
    print("Number cannot be divided by zero")
except ValueError:
    print("Enter a valid number")
