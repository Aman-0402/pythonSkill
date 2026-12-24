# Step 8: Indexing a 1D array
# Session 15: NumPy Basics


# ==== Indexing a 1D array ====
# Indexing a 1D array works like a list: position starts at 0, and negative positions
# count from the end.
# You can change an item by assigning to it.
# The dtype stays the same: The array is a whole-number array, so 5.7 was cut to 5.
# Choose the right dtype at the start if you need decimals.

# ---- Example ----
import numpy as np

a = np.array([10, 20, 30, 40, 50])

print(a[0])
print(a[2])
print(a[-1])
print(a[-2])

# ---- Example ----
import numpy as np

a = np.array([10, 20, 30])
a[1] = 99
print(a)

a[0] = 5.7
print(a)
