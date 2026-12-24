# Step 1: try and except
# Session 14: Exception Handling


# ==== try and except ====
# Put the risky code in try. Put the plan for a problem in except.
# - Python runs the try block.
# - If an error happens, it jumps to the except block.
# - If no error happens, the except block is skipped.
# - Then the program continues after the whole try statement.

# ---- Example ----
try:
    print(10 / 0)
except ZeroDivisionError:
    print("You cannot divide by zero")

print("The program keeps going")

# ==== Code after the error is skipped ====
# B is skipped. Once the error happens, the rest of the try block does not run.

# ---- Work out the output first, then press Run to check ----
try:
    print("A")
    print(5 / 0)
    print("B")
except ZeroDivisionError:
    print("C")
print("D")
