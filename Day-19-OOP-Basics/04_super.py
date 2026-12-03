class Person:
    def __init__(self, name):
        self.name = name

    def intro(self):
        print(f"Name: {self.name}")


class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course

    def show_course(self):
        print(f"Course: {self.course}")


s = Student("Onkar", "AIDS")
s.intro()
s.show_course()
