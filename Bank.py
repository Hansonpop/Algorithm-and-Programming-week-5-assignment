class BankAccount:
    bank_name = ('BCA')
    def __init__(self,Owner,Balance):
        self.Owner = Owner
        self.Balance = Balance
    def Deposit(self,amount):
        old = self.Balance
        self.Balance += amount
        print(f'You had {old} in your account, after depositing {amount}, you now have {self.Balance}')
    def Withdraw(self,amount):
        old = self.Balance
        self.Balance -= amount
        print(f'You had {old} in your account, after withdrawing {amount}, you now have {self.Balance}')
    def Show_balance(self):
        print(f'You currently have \"{self.Balance}\"')
    
A1 = BankAccount('Gilbert',200)
A1.Deposit(100)
A1.Withdraw(50)
A1.Show_balance()
