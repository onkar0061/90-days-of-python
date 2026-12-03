class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def increased_salary(self, amount):
        self.salary = self.salary + amount

e1 = Employee("Rahul", 25000)
print(e1.name, e1.salary)
e1.increased_salary(5000)
print(e1.name, e1.salary)