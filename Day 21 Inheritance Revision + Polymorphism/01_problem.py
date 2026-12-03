class Employee:
    def work(self):
        print("Employee is Working")
        
class Developer(Employee):
    def work(self):
        print("Developer is writing code")
class Designer(Employee):
    def work(self):
        print("Designer is designing UI")

e = Employee()
d = Developer()
ui = Designer()
e.work()
d.work()
ui.work()