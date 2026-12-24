# Step 10: Slicing a 1D array
# Session 15: NumPy Basics


# ==== Slicing a 1D array ====
# A slice takes a part of an array: a[start:stop:step]. The stop position is not
# included.

# ---- Example ----
import numpy as np

a = np.arange(10, 100, 10)
print(a)

print(a[2:5])
print(a[:3])
print(a[6:])
print(a[::2])
print(a[::-1])
print(a[-3:])

# ==== A slice is a view, not a copy ====
# This is the big difference from lists. A NumPy slice shares memory with the original.
# Change the slice and the original changes too.
# Use .copy() when you want an independent array.

# ---- Work out the output first, then press Run to check ----
import numpy as np

a = np.array([1, 2, 3, 4, 5])
part = a[1:4]
part[0] = 99

print(part)
print(a)

# ---- Example ----
import numpy as np

a = np.array([1, 2, 3, 4, 5])
safe = a[1:4].copy()
safe[0] = 99

print(safe)
print(a)
