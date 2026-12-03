python = int(input("Enter marks of python:"))
sql = int(input("Enter marks of SQL: "))
maths = int(input("Enter marks of Maths:"))
percentage = (python + sql + maths) / 3

if(percentage >= 75 and percentage <= 100):
    print("Student is passed with Distinction")
    
elif(percentage >=60 and percentage <= 74):
    print("Student is passed with First class")
    
elif(percentage>=50 and percentage <=59):
    print("Student is passed with second class ")
    
elif(percentage>=35 and percentage <= 49):
    print("Student is passed ")

else:
    print("Student is  Failed ")

print(percentage)