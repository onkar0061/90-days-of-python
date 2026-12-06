def calculate_total(price, quantity, discount=0):
    total = price * quantity - discount
    return total


print(calculate_total(100, 5, 50))
print(calculate_total(100, 4))
