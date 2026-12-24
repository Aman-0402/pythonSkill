# Step 3: Slicing
# Session 6: Lists


# ==== Slicing ====
# Slicing takes a part of a list. We write list[start:stop].
# - It starts at index 1.
# - It stops before index 4: the stop is not included.
# - A slice gives a new list.

# ---- From index 1 up to 4 ----
nums = [10, 20, 30, 40, 50, 60]
print(nums[1:4])

# ==== From the beginning ====
# Leave out the start to begin at the first item.

# ---- Example ----
nums = [10, 20, 30, 40, 50, 60]
print(nums[:3])

# ==== To the end ====
# Leave out the stop to go to the last item.

# ---- Example ----
nums = [10, 20, 30, 40, 50, 60]
print(nums[3:])

# ==== The last items ====
# Negative numbers work in a slice too. -2: means the last two items.

# ---- Example ----
nums = [10, 20, 30, 40, 50, 60]
print(nums[-2:])

# ==== Every second item ====
# A third number is the step. A step of 2 takes every second item.

# ---- Example ----
nums = [10, 20, 30, 40, 50, 60]
print(nums[::2])

# ==== Reverse a list ====
# A step of -1 goes backwards, so the list comes out reversed.

# ---- Example ----
nums = [10, 20, 30, 40, 50, 60]
print(nums[::-1])

# ==== Replace a part ====
# You can also assign to a slice to change several items at once.

# ---- Example ----
nums = [10, 20, 30, 40, 50]
nums[1:3] = [21, 31]
print(nums)
