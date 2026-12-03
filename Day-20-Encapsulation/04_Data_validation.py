class Product:
    def __init__(self,price):
        self.__price = price
    @property
    def price(self):
        return self.__price
    @price.setter
    def price(self,new_price):
        if new_price >0:
            self.__price = new_price
        else:
            print("Invalid Price")

p1 = Product(1000)
print(p1.price)
p1.price = 1500
print(p1.price)
p1.price = -500
print(p1.price)