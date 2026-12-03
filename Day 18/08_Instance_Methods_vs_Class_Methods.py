# Instance Methods vs. Class Methods
class Employee:
    company = "TCS"

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company


e1 = Employee()
e2 = Employee()

Employee.change_company("Infosys")

print(e1.company)
print(e2.company)
