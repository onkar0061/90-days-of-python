pin = int(input("Enter Your ATM pin: "))
withdrawal_amount = int(input("Enter The withdrawal amount: "))
if pin == 1234: 
    
    if(withdrawal_amount <= 10000 and withdrawal_amount > 0):
        print("collect Your Cash")
        
    else: 
        print("Insufficient balance ")
    
else:
    print("Incorrect PIN")
    
print("Remaining balance:" , 10000 - withdrawal_amount)