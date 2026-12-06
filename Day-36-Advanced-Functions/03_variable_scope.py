account_balance = 10000


def withdraw(amount):
    global account_balance
    account_balance -= amount


withdraw(2000)
print("Updated Balance:", account_balance)
