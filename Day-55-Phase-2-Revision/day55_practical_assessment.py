# ==================================
# Day 55: Practical Assessment
# Task 1: File Handling
# ==================================
with open("student.txt","w")as file:
    file.write("\nSakshi")
    print("File created Successfully")

with open("student.txt","r") as file:
    content = file.read()
    print(content)

# ==================================
# Practical Assessment: Task 2
# Topic: Exception Handling (Day 34)
# ==================================

try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(result)
except ValueError:
    print("Please enter a valid number.")
except ZeroDivisionError:
    print("Number is not divide by 0")
finally:
    print("Program Ended")

# ==================================
# Practical Assessment: Task 3
# Topic: Modules and Functions (Days 35–36)
# ==================================
