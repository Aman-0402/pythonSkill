# Step 6: f-strings (formatted strings)
# Session 3: Strings and Operators


# ==== f-strings (formatted strings) ====
# The cleanest way to mix text and variables.

# ---- Example ----
name = "Aman"
age = 25
print(f"My name is {name} and I am {age} years old")
print(f"Next year I will be {age + 1}")

# ==== Formatting numbers ====
# - .2f shows 2 decimal places.
# - , adds thousand separators.

# ---- Example ----
price = 49.5678
print(f"Price: {price:.2f}")
print(f"{1000000:,}")
