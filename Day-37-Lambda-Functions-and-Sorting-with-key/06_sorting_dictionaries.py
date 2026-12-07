employees = [
    {"name": "Onkar", "salary": 25000},
    {"name": "Rahul", "salary": 35000},
    {"name": "Amit", "salary": 20000},
    {"name": "Priya", "salary": 45000},
]
result = sorted(employees, key=lambda x: x["salary"], reverse=True)
print(result)
