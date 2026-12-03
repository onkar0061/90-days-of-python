product_price = int(input("Enter the product price: "))
product_quantity = int(input("Enter the prodduct quantity: "))
Total = product_price * product_quantity
if Total >= 1000:
    discount = Total * 10 / 100
    final_amount = Total - discount

    print(final_amount)
else:
    discount = 0
    final_amount = Total
print("The total shopping bill is: ", Total)
print("Discount: ", discount)
print("Final amount: ", final_amount)
