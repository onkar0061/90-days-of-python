students = {
    "Onkar": {"age": 23, "marks": 85},
    "Rahul": {"age": 22, "marks": 92},
    "Amit": {"age": 24, "marks": 78},
    "Priya": {"age": 21, "marks": 95}
}
for name, marks in students.items():
    
    if marks["marks"] >85 :
        print(name, marks["marks"])