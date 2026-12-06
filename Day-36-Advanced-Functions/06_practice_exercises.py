# Exercise 1 - Calculate Discount
import math


def calculate_discount(price, discount=10):
    discount_price = price - (price * discount / 100)
    return discount_price


print("Final price:", calculate_discount(1000, 10))


# Excercise 2 - Check Even
def check_even(number):
    if number % 2 == 0:
        return True
    else:
        return False


print(check_even(20))
print(check_even(15))

# Exercise 3 - Variable Scope

score = 50


def increase_score(points):
    global score
    score += points
    return score


print("Updated Score:", increase_score(30))


# Exercise 4 - *args
def find_maximum(*args):
    maximum = args[0]
    for num in args:
        if num > maximum:
            maximum = num
    return maximum


print("Maximum:", find_maximum(10, 45, 23, 95, 67))


# Exercise 5 - **kwargs


def product_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)


product_details(name="Laptop", price=55000, quantity=2, category="Electronics")
# Exercise 6 - Advanced Combination


def student_result(name, *marks, **details):
    
    # Display student name
    print("Student Name:", name)
    
    # Calculate total marks
    total = sum(marks)
    print("Total Marks:", total)
    
    # Calculate average marks
    average = total / len(marks)
    print("Average:", average)

    # Display additional details
    for key, value in details.items():
        print(key.capitalize() + ":", value)


student_result("Onkar", 80, 90, 70, course="Python")
