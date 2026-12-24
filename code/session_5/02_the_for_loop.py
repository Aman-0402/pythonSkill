# Step 2: The for loop
# Session 5: Loops


# ==== Looping through a string ====

# ---- Example ----
for letter in "Python":
    print(letter)

# ==== Looping through a list (preview) ====
# A list holds several values in square brackets. You will study lists later; for now,
# see that a loop can go through one.
# Ask: What is the loop variable in for letter in "Python":? What value does it hold in
# the third round?

# ---- Example ----
fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print("I like", fruit)

# ==== Printing on one line ====
# print() normally ends with a new line. end=" " changes that.

# ---- Example ----
for i in range(1, 6):
    print(i, end=" ")
