class Employee:
    company = "TCS"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

    def display(self):
        print(f"{self.name} {self.salary} {self.company}")


e1 = Employee("Onkar", 25465)
e2 = Employee("Rahul", 44748)
e1.display()
e2.display()

Employee.change_company("Infosys")
e1.display()
e2.display()