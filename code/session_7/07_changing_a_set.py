# Step 7: Changing a set
# Session 7: Tuples and Sets


# ==== Changing a set ====
# add(x) puts one item into the set.

# ---- Example ----
s = {1, 2}
s.add(3)
print(s)

# ==== update(): add many ====

# ---- Example ----
s = {1, 2}
s.update([3, 4, 5])
print(s)

# ==== remove(): take one out ====

# ---- Example ----
s = {1, 2, 3, 4, 5}
s.remove(5)
print(s)

# ==== discard(): no error ====
# discard(x) removes x, and stays quiet if it is missing.

# ---- Example ----
s = {1, 2, 3}
s.discard(99)
print(s)
