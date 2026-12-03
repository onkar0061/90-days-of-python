class Employee:
    
    def __init__(self, salary):
        self.__salary = salary
    
    @property
    def salary(self):
        return self.__salary
    @salary.setter
    def salary(self,new_salary):
        if  new_salary > 0 :
            self.__salary = new_salary
        else:
            print("Invalid Salary")

e1 = Employee(50000)
print(f"Initial salary : {e1.salary}")
e1.salary = 555000
print(f"Updated salary: {e1.salary}")
e1.salary = -520
