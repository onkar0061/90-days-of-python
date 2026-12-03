class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(f"Employee: {self.name}, Salary: {self.salary}")

e1 = Employee("Rahul", 25000)
e1.display()
e1.salary = 35000
e1.display()