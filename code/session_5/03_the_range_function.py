# Step 3: The range() function
# Session 5: Loops


# ==== See the numbers ====

# ---- Example ----
print(list(range(5)))
print(list(range(1, 6)))
print(list(range(0, 10, 2)))
print(list(range(10, 0, -2)))

# ==== Sum of 1 to 10 ====

# ---- Example ----
total = 0
for n in range(1, 11):
    total += n
print(total)

# ==== A multiplication table ====
# Ask: How would you print the numbers from 10 down to 1?

# ---- Example ----
number = 5
for i in range(1, 11):
    print(number, "x", i, "=", number * i)
