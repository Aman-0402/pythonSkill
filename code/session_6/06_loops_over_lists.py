# Step 6: Loops over lists
# Session 6: Lists


# ==== Adding up the items ====
# Start a total at 0 and add each item to it.

# ---- Example ----
nums = [4, 7, 10]
total = 0
for n in nums:
    total += n
print(total)

# ==== When you also need the index: range(len()) ====
# range(len(fruits)) gives the indexes 0, 1, 2 ...

# ---- Example ----
fruits = ["apple", "banana", "mango"]
for i in range(len(fruits)):
    print(i, fruits[i])

# ==== A shorter way (preview) ====
# A list comprehension builds the same list in one line. You will study it later.

# ---- Example ----
squares = [n * n for n in range(1, 6)]
print(squares)
