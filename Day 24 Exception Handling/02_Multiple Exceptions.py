try:
    a = int(input("Enter the value of a: "))
    b = int(input("Enter the value of b: "))
    result = a / b
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError:
    print("Please enter numbers only!")
else:
    print(result)
