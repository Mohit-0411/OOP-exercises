# Build a simple ATM simulation that uses all four parts of exception handling around a withdrawal operation.

# Create an ATM class
# Constructor takes balance. Add a withdraw(amount) method that raises ValueError if amount <= 0, raises ValueError if amount > self.balance, and otherwise deducts the amount and returns it.
# Write a use_atm(atm, amount) function
# Uses the full try / except / else / finally structure. The try calls atm.withdraw(amount). The except ValueError catches and prints the error. The else prints "Cash dispensed: $X". The finally always prints "Card ejected."
# Handle two different error types in withdraw
# Add a second except block in use_atm that catches TypeError — for when someone passes a string like "fifty" instead of a number.
# Test all four paths
# Run use_atm four times: a successful withdrawal, an insufficient funds error, a negative amount error, and a type error with a string input. Confirm "Card ejected." prints every single time.

class ATM:
    def __init__(self, balance):
        self.balance = balance

    def withdrawal(self, amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("Amount must be a numeric value.")
        if amount <= 0:
            raise ValueError("Amount must be more than 0.")
        if amount > self.balance:
            raise ValueError(f"Insufficient funds. Balance: ${self.balance}")
        self.balance -= amount
        return amount  


def use_atm(atm, amount):
    try:
        dispensed = atm.withdrawal(amount)
    except (ValueError, TypeError) as e:
        print(f"Transaction failed: {e}")
    else:
        print(f"Cash dispensed: ${dispensed}")
    finally:
        print("Card ejected.\n")


atm = ATM(300)
use_atm(atm, 40)
use_atm(atm, 400)     
use_atm(atm, -20)     
use_atm(atm, "forty")


    