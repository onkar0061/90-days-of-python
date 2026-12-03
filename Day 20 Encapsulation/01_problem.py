class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def show_balance(self):
        print(self.__balance)

    def deposit(self, amount):
        self.__balance = self.__balance + amount

    def withdraw(
        self,
        amount,
    ):
        if amount <= self.__balance:
            self.__balance = self.__balance - amount

        else:
            print("Insufficient Balance")

    def get_balance(self):
        return self.__balance


account = BankAccount(5000)
account.show_balance()
account.deposit(2000)
account.show_balance()
account.withdraw(1000)
account.show_balance()
print("Final Balance:", account.get_balance())
