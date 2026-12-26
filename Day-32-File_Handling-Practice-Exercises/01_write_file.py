with open("student.txt", "w") as file:
    file.write("Name: Onkar \nCourse: Python \nDay: 32 \nGoal: Python Developer")
    
print("File Created Successfully")

with open("student.txt","r") as file:
    content = file.read()
    print(content)
