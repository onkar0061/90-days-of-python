def calculator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "*":
        return a * b
    elif operator == "-":
        return a - b
    elif operator == "/":
        if b !  :
            return a / b
        else:
            return "cannot divide by zero"
    else:
        return "Invalid operator"


print(calculator(20, 10, "-"))
print(calculator(5, 4, "*"))
print(calculator(20, 5, "/"))
print(calculator(10, 0, "/"))
print(calculator(10, 5, "%"))