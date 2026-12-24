# Step 1: What is a tuple?
# Session 7: Tuples and Sets


# ==== What is a tuple? ====
# A tuple is like a list, but it cannot be changed after it is made. It uses round
# brackets ( ).

# ---- tuples.py ----
colors = ("red", "green", "blue")
print(colors)

# ==== A mixed tuple ====
# Like a list, a tuple can hold different types together.

# ---- Example ----
mixed = (1, "two", 3.0)
print(mixed)

# ==== A trap: one item ====
# Brackets alone do not make a tuple. (5) is just the number 5.

# ---- Example ----
a = (5)
print(type(a))

# ==== The fix: a comma ====
# The comma makes the tuple. A one-item tuple needs a trailing comma.

# ---- Example ----
b = (5,)
print(type(b))
