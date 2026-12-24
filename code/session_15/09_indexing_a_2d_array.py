# Step 9: Indexing a 2D array
# Session 15: NumPy Basics


# ==== Indexing a 2D array ====
# In a 2D array you give the row, then the column: a[row, column].
# - a[1, 2] means row 1, column 2, which is 6.
# - a[1][2] also works (index twice), but a[1, 2] is the NumPy way and is faster.

# ---- Example ----
import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])

print(a[0, 0])
print(a[1, 2])
print(a[2, 1])
print(a[-1, -1])
