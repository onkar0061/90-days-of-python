students = {
    "Onkar": 85,
    "Rahul": 92,
    "Amit": 78,
    "Priya": 95,
    "Sneha": 88
}
highest_marks = 0
second_highest = 0
second_Name = ""
current_name = ""
for name , marks in students.items():
    
    if marks > highest_marks:
        second_highest = highest_marks
        second_Name = current_name
        
        highest_marks = marks
        current_name = name
        
    else:
        if marks > second_highest:
            second_highest = marks
            second_Name = name
print(second_highest, second_Name)