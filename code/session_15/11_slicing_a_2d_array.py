# Step 11: Slicing a 2D array
# Session 15: NumPy Basics


# ==== Slicing a 2D array ====
# Give a slice for the rows, a comma, then a slice for the columns: a[rows, columns].
# The colon means "all": A lone : means everything in that direction. a[:, 1] reads as
# "all rows, column 1". Say it aloud as you write it.

# ---- Example ----
import numpy as np

a = np.arange(1, 17).reshape(4, 4)
print(a)

print(a[0:2, 1:3])
print(a[:, 0])
print(a[1, :])
print(a[2:, 2:])
