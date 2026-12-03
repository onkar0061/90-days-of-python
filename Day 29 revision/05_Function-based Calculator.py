def calculator(num1,num2,operator):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 != 0:
            return num1 / num2
        else:
            return "cannot divide by zero"
    else:
        return "Invalid operator!"
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter Your operator: ")

result = calculator(num1,num2, operator)
print(f"Result: {result}")