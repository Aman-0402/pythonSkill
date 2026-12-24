# Step 4: Unpacking
# Session 7: Tuples and Sets


# ==== Unpacking ====
# Unpacking puts the items of a tuple into separate variables in one line.

# ---- Example ----
point = (3, 4)
x, y = point
print(x)
print(y)

# ==== Unpack three items ====
# The number of variables must match the number of items.

# ---- Example ----
name, age, city = ("Aman", 20, "Delhi")
print(name)
print(age)
print(city)

# ==== Swap two variables ====

# ---- Example ----
a, b = 1, 2
a, b = b, a
print(a, b)
