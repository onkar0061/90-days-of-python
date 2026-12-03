class Student:
    def __init__(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, new_marks):
        if new_marks >= 0 and new_marks <= 100:
            self.__marks = new_marks
        else:
            print("Invalid Marks!")


s = Student(85)
print(f"Marks: {s.get_marks()}")
s.set_marks(-55)
print(f"Marks: {s.get_marks()}")
