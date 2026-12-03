students = {"Onkar": 85, "Rahul": 92, "Amit": 78, "Priya": 95}
lowest_Marks = list(students.values())[0]
students_Name = list(students.keys())[0]
for name, marks in students.items():
    if marks < lowest_Marks:
        lowest_Marks = marks
        students_Name = name


print(students_Name, lowest_Marks)
