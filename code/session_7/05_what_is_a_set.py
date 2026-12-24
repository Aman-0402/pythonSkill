# Step 5: What is a set?
# Session 7: Tuples and Sets


# ==== What is a set? ====
# A set is a collection of unique items inside curly brackets { }.

# ---- sets.py ----
s = {1, 2, 3}
print(s)

# ==== Duplicates disappear ====
# A set keeps one copy of every value.

# ---- Example ----
s = {3, 1, 2, 3, 1}
print(s)

# ==== The empty-set trap ====
# {} is an empty dictionary, not an empty set. Use set().

# ---- Example ----
print(type({}))
print(type(set()))

# ==== Remove duplicates from a list ====
# Careful: A set has no order. When you need the items in order, use sorted().

# ---- Example ----
nums = [1, 2, 2, 3, 4, 4, 5]
print(list(set(nums)))
