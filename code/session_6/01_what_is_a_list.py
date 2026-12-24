# Step 1: What is a list?
# Session 6: Lists


# ==== What is a list? ====
# A list keeps many values in one variable. We write the values inside square brackets [
# ], separated by commas.
# - The variable fruits holds three values.
# - The values stay in the order we wrote them.

# ---- lists.py ----
fruits = ["apple", "banana", "mango"]
print(fruits)

# ==== Numbers in a list ====
# A list can hold numbers too. Here are three marks in one variable.

# ---- Example ----
marks = [85, 90, 78]
print(marks)

# ==== How many items? len() ====
# len() tells you how many items are in a list.

# ---- Example ----
fruits = ["apple", "banana", "mango"]
print(len(fruits))

# ==== An empty list ====
# A list with nothing inside is written []. We start with an empty list when we want to
# add items later.

# ---- Example ----
items = []
print(items)
print(len(items))

# ==== Mixed types ====
# One list can hold different kinds of values: a number, text, a decimal and a True or
# False.

# ---- Example ----
mixed = [1, "two", 3.0, True]
print(mixed)

# ==== list() from a word ====
# list() turns other things into a list. A word becomes a list of letters.

# ---- Example ----
print(list("Python"))

# ==== list() from range() ====
# range() makes numbers. Put list() around it to see them as a list.

# ---- Example ----
print(list(range(1, 6)))

# ==== split() gives a list ====
# split() breaks a sentence into a list of words.
# Ask: What is the difference between [1, 2, 3] and "123"?

# ---- Example ----
print("a b c".split())
