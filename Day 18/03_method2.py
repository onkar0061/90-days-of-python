class Employee:
    def __init__(self, name , salary ) :
        self.name = name 
        self.salary = salary
    def display(self):
        print(f"Employee: {self.name}, Salary: {self.salary}")
e1 = Employee("Rahul", 14685)
e2 = Employee("Onkar", 48748)
e1.display()     
e2.display()   