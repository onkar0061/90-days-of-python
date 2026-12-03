class Employee :
    def work(self):
        print("Employee is working")
class Developer(Employee):
    def code(self):
        print("Developer is writing Python code")

e = Developer()
e.work()
e.code()