# Step 2: Reading a tuple
# Session 7: Tuples and Sets


# ==== Reading a tuple ====
# Reading a tuple works exactly like a list. First item: index 0.

# ---- Example ----
days = ("Mon", "Tue", "Wed", "Thu", "Fri")
print(days[0])

# ==== The last item ====

# ---- Example ----
days = ("Mon", "Tue", "Wed", "Thu", "Fri")
print(days[-1])

# ==== A slice ====

# ---- Example ----
days = ("Mon", "Tue", "Wed", "Thu", "Fri")
print(days[1:3])

# ==== Is it in the tuple? ====

# ---- Example ----
days = ("Mon", "Tue", "Wed", "Thu", "Fri")
print("Tue" in days)

# ==== Loop over a tuple ====

# ---- Example ----
colors = ("red", "green", "blue")
for c in colors:
    print(c)

# ==== count(): how many times ====

# ---- Example ----
t = (1, 2, 2, 3, 2)
print(t.count(2))

# ==== index(): where is it ====

# ---- Example ----
t = (1, 2, 2, 3, 2)
print(t.index(3))
