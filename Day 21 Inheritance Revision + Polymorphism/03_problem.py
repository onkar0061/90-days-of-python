class Payment:
    def pay(self):
        pass


class UPI(Payment):
    def pay(self):
        print("Payment using UPI")


class CreditCard(Payment):
    def pay(self):
        print("Payment using Credit Card")


class Cash(Payment):
    def pay(self):
        print("Payment using Cash")


payments = [UPI(), CreditCard(), Cash()]
for p in payments:
    p.pay()
