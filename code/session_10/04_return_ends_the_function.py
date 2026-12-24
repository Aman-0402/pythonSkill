# Step 4: return ends the function
# Session 10: Functions


# ==== return ends the function ====
# Code after a return never runs. A function can have several return lines, but only one
# runs.

# ---- Example ----
def sign(n):
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    return "zero"

print(sign(5), sign(-2), sign(0))

# ==== Functions that answer yes or no ====

# ---- Example ----
def is_even(n):
    return n % 2 == 0

print(is_even(10), is_even(7))
if is_even(4):
    print("4 is even")
