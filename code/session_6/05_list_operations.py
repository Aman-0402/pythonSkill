# Step 5: List operations
# Session 6: Lists


# ==== List operations ====
# Some operators you already know work on lists too. Start with +, which joins two lists
# into a new one.

# ---- Example ----
a = [1, 2, 3]
b = [4, 5]
print(a + b)

# ==== * repeats a list ====
# * repeats a list.

# ---- Example ----
b = [4, 5]
print(b * 3)

# ==== in and not in ====
# in and not in check whether a value is present.

# ---- Example ----
a = [1, 2, 3]
print(2 in a)
print(7 not in a)

# ==== == compares lists ====
# == compares all the items, in order.

# ---- Example ----
a = [1, 2, 3]
print(a == [1, 2, 3])
print(a == [3, 2, 1])

# ==== Copying a list ====
# b = a does not copy the list. Both names point to the same list, so changing one
# changes the other.

# ---- Example ----
a = [1, 2, 3]
b = a
b.append(4)
print(a)
