# Step 5: Writing good conditions
# Session 4: Conditional Statements


# ==== Combining with and, or, not ====

# ---- Example ----
age = 30
income = 25000
if age >= 18 and income > 20000:
    print("Loan approved")
if age < 18 or age > 60:
    print("Special ticket")
else:
    print("Normal ticket")

# ==== Chained comparison ====
# Python lets you write a range check the way you would in maths.

# ---- Example ----
age = 30
print(18 <= age <= 60)
print(18 <= age and age <= 60)

# ==== Checking membership ====

# ---- Example ----
letter = "e"
if letter in "aeiou":
    print("Vowel")
else:
    print("Consonant")

# ==== Truthy and falsy values ====
# A condition does not have to be a comparison. Empty or zero values count as False, and
# everything else counts as True.

# ---- Example ----
name = ""
if name:
    print("Hello", name)
else:
    print("Name is empty")

# ==== Comparing text safely ====
# Text comparison is case-sensitive. Convert first with lower() so YES, Yes and yes all
# work.

# ---- Example ----
answer = "YES"
if answer.lower() == "yes":
    print("Confirmed")
else:
    print("Cancelled")
