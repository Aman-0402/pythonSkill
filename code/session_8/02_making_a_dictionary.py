# Step 2: Making a dictionary
# Session 8: Dictionaries


# ==== Making a dictionary ====
# - {} is an empty dictionary (that is why an empty set needs set()).
# - dict(x=1, y=2) works when the keys are simple names.
# - dict() also accepts a list of (key, value) tuples.

# ---- Example ----
empty = {}
a = {"x": 1, "y": 2}
b = dict(x=1, y=2)
c = dict([("x", 1), ("y", 2)])
print(empty, a, b, c)
print(a == b == c)

# ==== Repeated keys ====

# ---- Work out the output first, then press Run to check ----
d = {"a": 1, "b": 2, "a": 3}
print(d)
print(len(d))
