# Step 2: The if ... else statement
# Session 4: Conditional Statements


# ==== The if ... else statement ====
# else runs when the condition is False. Exactly one of the two blocks runs.
# The same idea with a number: % gives the remainder, so number % 2 == 0 means the
# number is even.
# - else has no condition of its own.
# - else also ends with a colon and has an indented block.
# - else lines up with the if it belongs to.

# ---- Two choices ----
weather = "rain"
if weather == "rain":
    print("Take an umbrella")
else:
    print("Enjoy the sun")

# ---- Even or odd ----
number = 7
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
