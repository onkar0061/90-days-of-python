class Employee:
    company = "TCS" # Class Attribute
    def __init__(self, name, salary):
        self.name = name # Instance attribute
        self.salary = salary
e1 = Employee("Onkar",123)
e2 = Employee("Rahul", 345)
print(e1.name, e1.company)
print(e2.name, e2.company)
        