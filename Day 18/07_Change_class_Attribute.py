class Employee:
    company = "TCS"
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
e1 = Employee("Onkar",123)
e2 = Employee("Rahul", 345)
print( e1.company)
print( e2.company)
Employee.company = "Infosys"
print( e1.company)
print( e2.company)
        