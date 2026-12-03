import sqlite3 

from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
    

class UPI(Payment):
        
    def pay(self,amount):
        print(f"Paid {amount} Using UPI")
        
class CreditCard(Payment):
    
    def pay(self,amount):
        print(f"Paid {amount} Using credit") 
        
        
p = UPI()
p.pay(500)

p2 = CreditCard()
p2.pay(1000)