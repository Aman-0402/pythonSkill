# Step 8: Set operations
# Session 7: Tuples and Sets


# ==== Set operations ====
# Sets work like school maths. We use two sets, a and b, on the next slides.

# ---- Example ----
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a)
print(b)

# ==== Union: everything ====
# a | b gives everything in either set.

# ---- Example ----
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a | b)

# ==== Intersection: what is common ====
# a & b gives only what is in both sets.

# ---- Example ----
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a & b)

# ==== Difference: only in a ====
# a - b gives what is in a but not in b.

# ---- Example ----
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a - b)
