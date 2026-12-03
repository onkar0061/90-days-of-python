marks = {
        "Onkar": 85,
        "Rahul": 92,
        "Amit": 78,
        "Priya": 95
    }
highest = 0
s_Name= ""
for name ,mark in marks.items():
        if mark > highest:
            highest = mark
            s_Name = name
print(s_Name, highest)