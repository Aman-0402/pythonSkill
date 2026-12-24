# Step 4: Array attributes
# Session 15: NumPy Basics


# ==== Array attributes ====
# Every array knows facts about itself. They are attributes, so there are no brackets.
# - shape is (2, 3): 2 rows and 3 columns.
# - size is 2 * 3 = 6.
# - len(a) gives only the length of the first dimension (the number of rows).

# ---- Example ----
import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])

print(a.ndim)
print(a.shape)
print(a.size)
print(len(a))
