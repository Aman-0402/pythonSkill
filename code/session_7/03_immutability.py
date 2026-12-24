# Step 3: Immutability
# Session 7: Tuples and Sets


# ==== Make a new tuple instead ====
# You cannot change a tuple, but you can build a new one and give it the same name.

# ---- Example ----
t = (10, 20, 30)
t = t + (40,)
print(t)

# ==== Repeat a tuple ====
# * repeats a tuple. It also makes a new tuple.

# ---- Example ----
a = (1, 2)
print(a * 3)
