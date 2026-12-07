# Exercise 1 – Lambda
square = lambda x: x ** 2
print(square(8))

# Multiple arguments
largest = lambda a,b :  a if a > b else b
print(largest(25,40))
# Map
numbers = [1, 2, 3, 4, 5]
square = list(map(lambda x: x*x, numbers))
print(square)

# Filter 
numbers = [10, 15, 20, 25, 30, 35, 40]
even = list(filter(lambda x: x % 2 == 0 ,numbers ))
print(even)

# Sorting 

names = ["Onkar", "Amit", "Christopher", "Raj", "Priya"]
result = sorted(names,  key= len)
print(result)

# Real world challenge

products = [
    {"name": "Laptop", "price": 55000},
    {"name": "Mouse", "price": 500},
    {"name": "Keyboard", "price": 1500},
    {"name": "Monitor", "price": 12000}
]
result = sorted(products, key = lambda x: x["price"], reverse= False )
print(result)