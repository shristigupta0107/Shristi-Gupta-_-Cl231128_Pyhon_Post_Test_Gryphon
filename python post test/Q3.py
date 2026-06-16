from abc import ABC,abstractmethod

class Payment(ABC):
    
    @abstractmethod
    def pay(self):
        pass
    
    @abstractmethod
    def receipt(self):
        pass
    
    
class GPay(Payment):
    def pay(self):
        print("Payment made through GPAy")
        
    def receipt(self):
        print("GPay receipt Granted")
        
class CreditCard(Payment):
    def pay(Self):
        print("Payment made through CreditCard")
    def receipt(self)   :
        print(" CreditCard Receipt genrated")
        
g = GPay()
c = CreditCard()

g.pay()
g.receipt()

c.pay()
c.receipt()
