class Account:
    def __init__(self, acc_no, balance):
        self.acc_no = acc_no
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient Balance")

    def view(self):
        print("Account:", self.acc_no, "Balance:", self.balance)
        print()

accounts = []
for i in range(1, 4):
    print(f"Account no.{i}")
    acc_no = int(input("Enter account number:"))
    balance = int(input("Enter initial balance:"))
    acc = Account(acc_no, balance)
    
    dep = float(input("Enter Deposit amount:"))
    acc.deposit(dep)

    wdr = float(input("Enter withdrawal amount:"))
    acc.withdraw(wdr)

    accounts.append(acc)
    print()

for acc in accounts:
    acc.view()
    
        
 