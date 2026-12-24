# Step 4: Nested conditions
# Session 4: Conditional Statements


# ==== Nested conditions ====
# An if inside another if is called a nested condition. The inner check happens only if
# the outer one is True.
# A bigger one, with a different message for each case:
# - Each level is indented 4 more spaces.
# - An else belongs to the if at the same indentation.

# ---- The smallest nested example ----
logged_in = True
is_admin = False
if logged_in:
    print("Welcome")
    if is_admin:
        print("Open the admin panel")

# ---- Example ----
age = 25
has_id = True
if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("Show your ID")
else:
    print("Too young")

# ==== Nested or and? ====
# When you only need both checks to pass, and is shorter and easier to read.
# Use nesting when you need a different message for each failure, as in the first
# example.

# ---- Example ----
age = 25
has_id = True
if age >= 18 and has_id:
    print("Entry allowed")
else:
    print("Not allowed")

# ==== Largest of three numbers ====
# Ask: Can you write the same program with and and elif? Which is easier to read?

# ---- Example ----
a, b, c = 12, 45, 30
if a >= b:
    if a >= c:
        print(a, "is largest")
    else:
        print(c, "is largest")
else:
    if b >= c:
        print(b, "is largest")
    else:
        print(c, "is largest")
