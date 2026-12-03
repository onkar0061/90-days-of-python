try:
    a = int(input("enter a number:"))
    b = int(input("enter b number:"))
    print(a/b)
except ValueError:  
    print("Please enter a valid number")
except ZeroDivisionError:
    print("not divisible by zero")
    