# Step 7: reshape, flatten and transpose
# Session 15: NumPy Basics


# ==== reshape, flatten and transpose ====
# reshape gives the same numbers a new shape. The new shape must hold the same total
# count.
# - 12 numbers can be 3 x 4, 4 x 3, 2 x 6 or 2 x 2 x 3, but not 5 x 3.
# - Use -1 for "work this size out for me": a.reshape(3, -1).

# ---- Example ----
import numpy as np

a = np.arange(1, 13)
print(a)

print(a.reshape(3, 4))
print(a.reshape(4, 3))
print(a.reshape(2, 2, 3).shape)

# ---- Example ----
import numpy as np

a = np.arange(1, 7).reshape(2, 3)
print(a)
print(a.T)
print(a.T.shape)
print(a.flatten())
print(a.reshape(-1))
