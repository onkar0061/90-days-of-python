try:
    a = float(input("Enter the value of a: "))
    b = float(input("Enter the value of b: "))
    operator = input("Select The operator  (+, -, *, /):")

    if operator == "+":
        result = a + b

    elif operator == "-":
        result = a - b

    elif operator == "*":
        result = a * b

    elif operator == "/":
        result = a / b

    else:
        raise ValueError("Invalid operator")

except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError as e:
    print(e)
else:
    print("result:", result)
finally:
    print("Calculator closed!")
