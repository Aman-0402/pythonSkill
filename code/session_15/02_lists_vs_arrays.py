# Step 2: Lists vs arrays
# Session 15: NumPy Basics


# ==== Lists vs arrays ====
# A list repeats when you multiply it. An array does maths on every item.
# This is called vectorised (or element-wise) maths. No loop needed.

# ---- Example ----
import numpy as np

nums = [1, 2, 3]
arr = np.array([1, 2, 3])

print(nums * 2)
print(arr * 2)
print(nums + nums)
print(arr + arr)

# ---- Example ----
import numpy as np

prices = np.array([100, 250, 80, 400])

print(prices * 1.18)
print(prices - 20)
print(prices > 200)
