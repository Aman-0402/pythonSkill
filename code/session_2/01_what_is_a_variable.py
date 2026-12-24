# Step 1: What is a variable?
# Session 2: Variables and Data Types


# ==== What is a variable? ====
# A variable is a named container that stores a value in memory.
# Think of a labelled box: the label is the variable name and the thing inside is the
# value.

# ---- variables.py ----
name = "Aman"
age = 25
print(name)
print(age)

# ==== Changing a variable ====
# A variable can be changed at any time. The newest value replaces the old one.
# Ask: What will print(age) show after age = 26?

# ---- Example ----
age = 25
age = 26
print(age)

# ==== Assign several at once ====

# ---- Example ----
a, b, c = 1, 2, 3
x = y = 0
print(a, b, c)
print(x, y)
