class Vehical:
    def __init__(self, brand):
        self.brand = brand

    def show_brand(self):
        print("Brand:", self.brand)


class Car(Vehical):
    def drive(self):
        print("Car is driving")


c = Car("BMW")
c.show_brand()
c.drive()