# Step 2: Catching specific errors
# Session 14: Exception Handling


# ==== Catching specific errors ====
# Name the error you expect. Different errors can have different plans.
# - Python checks the except blocks in order and runs the first match.
# - The failed calls print their message and then give back None.

# ---- Example ----
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("b cannot be zero")
    except TypeError:
        print("both must be numbers")

print(divide(10, 2))
print(divide(10, 0))
print(divide(10, "x"))

# ==== The error message: as e ====
# as e gives a name to the error object. Printing it shows Python's own message.

# ---- Example ----
try:
    number = int("abc")
except ValueError as e:
    print("Problem:", e)
    print(type(e).__name__)
