# Bank Account System
# Create a class BankAccount with attributes like account_number, owner_name, and balance.
# Include methods for:
# Depositing money.
# Withdrawing money (ensure sufficient balance).
# Checking the account balance.

class BankAccount:
    def __init__(self,account_number,owner_name,balance):
        self.account_number=account_number
        self.owner_name=owner_name
        self.balance=balance
        
        
    def check_balance(self):
        print(f"Account Balance is Rs.{self.balance} ")
        
    def deposite(self,amount):
        if amount <= 0:
            print("deposite amount should be positive")
            return
        self.balance+=amount
        print(f"Deposite amount Rs {amount}. New balance is Rs.{self.balance}")
        
    def withdraw(self,amount):
        if amount <= 0:
            print("amount should be positive value ")
            
        elif amount > self.balance:
            print("insuffienct balance ")
        else:
            self.balance -=amount
            print(f"withdraw amount is Rs.{amount} , New balance is Rs,{self.balance}")
        
        
ob=BankAccount("12345690","sujan thadarai",12000)
# ob.check_balance()
ob.deposite(2000)

ob.withdraw(2000)

        