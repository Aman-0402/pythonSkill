# Step 3: return
# Session 10: Functions


# ==== return ====
# return sends a value back to the place where the function was called, and ends the
# function.

# ---- Example ----
def square(n):
    return n * n

result = square(7)
print(result)
print(square(3) + square(4))

# ==== print() is not return ====
# - print() only shows a value on the screen.
# - return gives the value back so you can keep using it.
# - A function with no return gives back None.
# Ask: Why is show_double(5) + 1 an error but get_double(5) + 1 works?

# ---- Example ----
def show_double(n):
    print(n * 2)

def get_double(n):
    return n * 2

a = show_double(5)
b = get_double(5)
print(a)
print(b)
