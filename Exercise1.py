# Model a bank account in Python. A bank account is a perfect real-world object: it has data (an owner's name, a balance) and behaviours (deposit money, withdraw money, check balance).

# Create a class
# called
# BankAccount
# .
# Store two pieces of data
# on each account: the owner's name and the current balance (starting at 0).
# Add a deposit method
# that adds money to the balance.
# Add a withdraw method
# that subtracts money — but only if there are enough funds.
# Add a get_balance method
# that prints the current balance.
# Create two different account objects
# and test that they are independent (one's balance doesn't affect the other's).

class BankAccount():
    def __init__(self,owner_name):
        self.owner_name=owner_name
        self.balance=0
        self.history=[]
    def deposit(self,amount):
        self.balance+=amount
        print(f"CURRENT BALANCE : {self.balance}")
    def withdraw(self,amount):
        if self.balance<amount:
            print("Insufficient funds .")
        else:
            self.balance-=amount
            print(f"CURRENT BALANCE : {self.balance}")
    def get_balance(self):
        print(f"BALANCE : {self.balance}")

    def print_history(self):
        print(f"\nTransaction History for {self.owner_name}")
        if not self.history:
            print("No transactions recorded.")
        else:
            for transaction in self.history:
                print(transaction)



mohit=BankAccount("mohit")
lily=BankAccount("lily")

mohit.deposit(20000)
lily.deposit(29999)

mohit.withdraw(14978)
lily.withdraw(12987)

mohit.get_balance()
lily.get_balance()

mohit.print_history()
lily.print_history()
