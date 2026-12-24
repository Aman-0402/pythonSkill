# Step 4: Basic operators
# Session 2: Variables and Data Types


# ==== Arithmetic ====
# - / always returns a float.
# - // is floor division.
# - % is the remainder.
# - `` is the power**.

# ---- Example ----
a, b = 10, 3
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

# ==== Assignment operators ====

# ---- Example ----
x = 10
x += 5
x -= 3
x *= 2
x /= 4
print(x)

# ==== Operator precedence ====
# Python works in this order: (), then **, then * / // %, then + -.

# ---- Example ----
print(2 + 3 * 4)
print((2 + 3) * 4)
