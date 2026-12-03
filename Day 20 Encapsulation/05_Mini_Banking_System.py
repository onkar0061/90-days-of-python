class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance = self.__balance + amount
            print(f"Deposited:{amount}")
        else:
            print("Invalid Amount")

    def withdraw(self, amount):
        if amount > 0:
            print("Invalide Withdrawn Amount")
        elif amount > self.__balance:

            print("Insufficient balance ")

        else:
            self.__balance = self.__balance - amount
            print(f"Withdrawn Amount: {amount}")

    @balance.setter
    def balance(self, new_balance):
        if new_balance >= 0:
            self.__balance = new_balance
        else:
            print("Invalid Amount")


account = BankAccount(5000)
account.deposit(2000)
account.withdraw(1500)
account.withdraw(100000)
account.deposit(-500)
print(f"Final Balance: {account.balance}")
