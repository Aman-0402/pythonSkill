# Practice: session 14, Exception Handling
# Solve each exercise live. Run the whole file, or one exercise at a time.

# ==== Exercise 1 ====
# write a function safe_divide(a, b) that returns None when b is 0
def safe_divide(a, b):
    pass

print(safe_divide(10, 2))
print(safe_divide(10, 0))

# ==== Exercise 2 ====
# add up the numbers and skip the items that are not numbers
items = ["10", "x", "25", "", "5"]
total = 0

# ==== Exercise 3 ====
# raise a ValueError if the password is shorter than 6 characters
def check_password(p):
    pass

try:
    check_password("abc")
except ValueError as e:
    print("Rejected:", e)
