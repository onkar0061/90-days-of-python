class Shapes:
    def area(self):
        pass
    
class Rectangle(Shapes):
    def __init__(self, width, height):
        self.width = width
        self.height = height
        
    def area(self):
        return self.width * self.height

class Square(Shapes):
    def __init__(self, sides):
        self.sides = sides
        
    def area(self):
        return self.sides  * self.sides
    

r = Rectangle(4,6)
print(f"Rectangle Area: {r.area()}")
s = Square(5)
print(f"Square Area: {s.area()}")
        