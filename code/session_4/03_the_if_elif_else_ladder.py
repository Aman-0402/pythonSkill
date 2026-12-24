# Step 3: The if ... elif ... else ladder
# Session 4: Conditional Statements


# ==== The if ... elif ... else ladder ====
# Use elif (short for else if) when there are more than two choices. Python checks from
# the top and runs the first block whose condition is True, then skips the rest.
# The same idea with more choices, a grade ladder:
# - You can have as many elif blocks as you need.
# - else is optional and always comes last.
# - Only one block in the whole ladder runs.
# Ask: What grade does marks = 75 give? What about marks = 74?

# ---- Three choices ----
temperature = 30
if temperature > 35:
    print("Very hot")
elif temperature > 25:
    print("Warm")
else:
    print("Cool")

# ---- Grade ladder ----
marks = 82
if marks >= 90:
    print("Grade A+")
elif marks >= 75:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
elif marks >= 40:
    print("Grade C")
else:
    print("Fail")

# ==== Order matters ====
# Put the most specific condition first. Here the first test is True for 82, so the
# better grade is never reached.

# ---- Run it and spot the bug ----
marks = 82
if marks >= 40:
    print("Grade C")
elif marks >= 75:
    print("Grade A")

# ==== Separate ifs or elif? ====
# Separate if statements are all checked. An elif is checked only if the earlier ones
# were False.

# ---- Example ----
x = 15
print("Separate ifs:")
if x > 10:
    print("more than 10")
if x > 5:
    print("more than 5")
print("With elif:")
if x > 10:
    print("more than 10")
elif x > 5:
    print("more than 5")
