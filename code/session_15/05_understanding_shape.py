# Step 5: Understanding shape
# Session 15: NumPy Basics


# ==== Understanding shape ====
# The comma in (3,): A tuple with one item is written (3,). The comma tells Python it is
# a tuple. So (3,) means a 1D array with 3 items.

# ---- Example ----
import numpy as np

print(np.array([1, 2, 3]).shape)
print(np.array([[1, 2, 3]]).shape)
print(np.array([[1], [2], [3]]).shape)
print(np.zeros((2, 3, 4)).shape)

# ---- Work out the shape first, then press Run to check ----
import numpy as np

a = np.zeros((4, 5))
print(a.shape)
print(a.size)
print(a.ndim)
