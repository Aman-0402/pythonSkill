# Step 5: Raising your own errors
# Session 14: Exception Handling


# ==== Raising your own errors ====
# You can raise an exception yourself with raise, when your code finds something wrong.
# - Choose the right type: ValueError for a bad value, TypeError for a bad type.
# - Write a clear message so the next person knows what went wrong.
# - The function that finds the problem raises. The code that calls it decides what to
#   do and catches.

# ---- Example ----
def set_age(age):
    if age < 0:
        raise ValueError("age cannot be negative")
    return age

try:
    set_age(-3)
except ValueError as e:
    print("Caught:", e)

print(set_age(20))

# ==== Your own exception class ====
# A custom exception is a class that inherits from Exception. We learn classes properly
# later; for now just copy this pattern when you want an error with your own name.

# ---- Example ----
class LowBalanceError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise LowBalanceError("not enough money")
    return balance - amount

try:
    print(withdraw(100, 30))
    print(withdraw(100, 500))
except LowBalanceError as e:
    print("Sorry:", e)
