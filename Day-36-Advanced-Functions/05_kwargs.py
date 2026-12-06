def employee_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)


employee_details(name="Onkar", age=23, department="IT", salary=30000)
