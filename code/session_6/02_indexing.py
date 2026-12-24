# Step 2: Indexing
# Session 6: Lists


# ==== The first item ====
# Write the index in square brackets after the list name. The first item is index 0.

# ---- Example ----
fruits = ["apple", "banana", "mango", "kiwi"]
print(fruits[0])

# ==== Another position ====
# Index 2 is the third item, because we start counting at 0.

# ---- Example ----
fruits = ["apple", "banana", "mango", "kiwi"]
print(fruits[2])

# ==== The last item ====
# A negative index counts from the end. -1 is the last item.

# ---- Example ----
fruits = ["apple", "banana", "mango", "kiwi"]
print(fruits[-1])

# ==== Second from the end ====
# -2 is the second item from the end.
# Ask: What is fruits[-4]? What happens with fruits[4]?

# ---- Example ----
fruits = ["apple", "banana", "mango", "kiwi"]
print(fruits[-2])

# ==== Change an item ====
# Unlike a string, a list can be changed. Put the new value into an index with =.

# ---- Example ----
fruits = ["apple", "banana", "mango"]
fruits[1] = "orange"
print(fruits)
