# Bank Account Class
class BankAccount:
    def __init__(self):
        self.__balance = 10000
        
    def deposit(self,amount):
        self.__balance += amount
        print("Deposited:",amount)
        print("New Balance:",self.__balance)
        
    def withdraw(self,amount):
        if amount > self.__balance:
            print("Insufficient!")
        else:
            self.__balance -= amount
            print("Withdrawn:",amount)
            print("New Balance:",self.__balance)
            
    def get_balance(self):
        print("Current Balance:",self.__balance)
acc1 = BankAccount()
acc2 = BankAccount()

acc1.deposit(2000)
acc2.withdraw(500)

acc1.deposit(3000)
acc2.withdraw(15000)

acc1.get_balance()
acc2.get_balance()