# Step 7: Operators
# Session 3: Strings and Operators


# ==== Arithmetic (quick revision) ====

# ---- Example ----
print(10 + 3, 10 - 3, 10 * 3, 10 / 3, 10 // 3, 10 % 3, 10 ** 3)

# ==== Comparison operators ====
# The result is always True or False.
# Classic beginner mistake: = assigns and == compares. Do not mix them up.

# ---- Example ----
a, b = 10, 20
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= 10)
print(a <= 5)

# ==== Logical operators ====

# ---- Example ----
age = 22
marks = 80
print(age > 18 and marks > 75)
print(age > 25 or marks > 75)
print(not age > 18)

# ==== Comparing strings ====
# Comparison is case-sensitive.

# ---- Example ----
print("apple" == "apple")
print("Apple" == "apple")
print("a" < "b")

# ==== Membership and identity (brief) ====

# ---- Example ----
print("py" in "python")
x = None
print(x is None)

# ==== Operator precedence (high to low) ====
# - ()
# - **
# - * / // %
# - + -
# - comparison operators
# - not
# - and
# - or

# ---- Example ----
print(5 + 3 > 7 and 10 % 3 == 1)
