# Step 3: Broadcasting
# Session 16: NumPy Operations


# ==== Broadcasting ====
# Broadcasting is how NumPy combines arrays of different shapes. The smaller one is
# stretched to fit the bigger one.
# - a + 10: the single number is used for every item.
# - a + row: the row [100 200 300] is added to each row.
# - a + col: the column is added to each column (the 10 goes across row 0, the 20 across
#   row 1).

# ---- Example ----
import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])

print(a + 10)

row = np.array([100, 200, 300])
print(a + row)

col = np.array([[10],
                [20]])
print(a + col)
