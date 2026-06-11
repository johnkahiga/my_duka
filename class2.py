from datetime import date
today = date.today()



class BankAccount:
    def __init__(self,account_number,owner_name,balance,date_opened=today):
        self.account_number=account_number
        self.owner_name=owner_name
        self.balance=balance
        self.date_opened=date_opened
        self.is_active = True

    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            print(f'Deposited {amount}.New balance {self.balance}')
        else:
            print('Deposit must be positive')
    
    def withdraw(self,amount):
        if amount>self.balance:
            print(f"insufficient funds, your balance is{self.balance}")
        else:
            self.balance-=amount
            print(f'Withrdew {amount}.New balance {self.balance}')
    
    def check_balance(self):
        print(f'Current balance {self.balance}')

    def display_info(self):
        print('Account information')
        print(f'owner Name: {self.owner_name} Account Number: {self.account_number}  Current Balance: {self.balance} Date opened: {self.date_opened}')
        print('---------------------')
    
    def close_account(self):
        if  self.is_active:
                if self.balance>0:
                    print(f"Returning remaining balance of {self.balance} to {self.owner_name}.")
                    self.balance = 0.0
                
                    self.is_active = False
                    print("Account closed successfully.")
                else:
                    print("Account closed successfully.")
        else:
            print("Account is already closed.")


account1=BankAccount(1124,'John Kahiga',5000)
account1.display_info()
account1.deposit(400)
account1.withdraw(600)
account1.check_balance()
account1.close_account()
account1.deposit(50)


account2=BankAccount(1134,'Ester Njeri',40000)
account2.display_info()
account2.deposit(4000)
account2.withdraw(6050)
account2.check_balance()
account2.close_account()
account2.deposit(50)

