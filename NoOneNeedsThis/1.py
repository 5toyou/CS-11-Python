class BankAccount:
    def __init__(self, owner, balance=0.0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
        else:
            print(f"the {amount} amount is invalid")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
        else:
            print("error")

    def get_balance(self):
        print(f"balance is: {self.balance}")
        return self.balance


# Create an account for Alice with an initial balance of $100
my_account = BankAccount("Alice", 100.0)

# Test depositing
my_account.deposit(50)  # Output: Deposited $50. New balance: $150.0

# Test withdrawing
my_account.withdraw(30)  # Output: Withdrew $30. New balance: $120.0

# Test withdrawing too much
my_account.withdraw(500)  # Output: Error: Insufficient funds or invalid amount.

# Check final balance
my_account.get_balance()  # Output: Balance for Alice: $120.0