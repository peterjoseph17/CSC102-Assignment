from account import Account

class Savings(Account):

    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)

        self.interest_rate = 0.02
        self.withdraw_limit = 100


    # Override withdraw method
    def withdraw(self, amount):

        if amount > self.withdraw_limit:
            print(f"Withdrawal cannot be more than ${self.withdraw_limit}")

        else:
            super().withdraw(amount)


    def apply_interest(self):

        interest = self.get_balance() * self.interest_rate

        self.deposit(interest)

        print(f"Interest of {interest} applied. New balance: {self.get_balance()}")


# Test the Savings account
print("----Savings Account----")

savings = Savings("Alice", 1000)

print(f"Initial balance: {savings.get_balance()}")

savings.deposit(500)

savings.withdraw(50)

savings.withdraw(200)

savings.apply_interest()