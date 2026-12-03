class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show_details(self):
        print(f"Name: {self.name}, Salary: {self.salary}")

    @staticmethod
    def is_high_salary(salary):
        return salary > 50000


class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def show_language(self):
        print(f"Language: {self.language}")


e = Developer("Onkar", 660000, "Python")
e.show_details()
e.show_language()
print(f"High salary: {Employee.is_high_salary(600000)}")
