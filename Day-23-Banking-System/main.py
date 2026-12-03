
from abc import ABC, abstractmethod


# Abstract Class
class BankAccountTemplate(ABC):

    @abstractmethod
    def account_type(self):
        pass


# Parent Class
class BankAccount(BankAccountTemplate):

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"₹{amount} deposited successfully!")
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")

        elif amount > self.__balance:
            print("Insufficient balance!")

        else:
            self.__balance -= amount
            print(f"₹{amount} withdrawn successfully!")


# Saving Account
class SavingAccount(BankAccount):

    def account_type(self):
        return "Saving Account"


# Current Account
class CurrentAccount(BankAccount):

    def account_type(self):
        return "Current Account"


# Main Function
def main():

    print("===== WELCOME TO PYTHON BANKING SYSTEM =====")

    name = input("Enter account holder name: ")

    try:
        balance = float(input("Enter initial balance: "))

        if balance < 0:
            print("Initial balance cannot be negative!")
            return

    except ValueError:
        print("Please enter a valid balance!")
        return

    print("\nSelect Account Type:")
    print("1. Saving Account")
    print("2. Current Account")

    account_choice = input("Enter your choice: ")

    if account_choice == "1":
        account = SavingAccount(name, balance)

    elif account_choice == "2":
        account = CurrentAccount(name, balance)

    else:
        print("Invalid account type!")
        return

    # Banking Menu
    while True:

        print("\n===== BANKING MENU =====")
        print("1. Account Details")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            print("\nAccount Holder:", account.name)
            print("Account Type:", account.account_type())
            print("Account Balance: ₹", account.get_balance())

        elif choice == "2":

            try:
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)

            except ValueError:
                print("Please enter a valid amount!")

        elif choice == "3":

            try:
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)

            except ValueError:
                print("Please enter a valid amount!")

        elif choice == "4":

            print("Current Balance: ₹", account.get_balance())

        elif choice == "5":

            print("Thank you for using Python Banking System!")
            break

        else:
            print("Invalid choice! Please try again.")


# Program Execution
if __name__ == "__main__":
    main()
