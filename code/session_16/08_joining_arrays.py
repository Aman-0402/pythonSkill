# Step 8: Joining arrays
# Session 16: NumPy Operations


# ==== Joining arrays ====
# - axis=0 adds the second table below the first (more rows).
# - axis=1 adds it beside the first (more columns).
# - The sizes of the other direction must match.

# ---- Example ----
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.concatenate([a, b]))
print(np.vstack([a, b]))
print(np.hstack([a, b]))

# ---- Example ----
import numpy as np

t1 = np.array([[1, 2],
               [3, 4]])
t2 = np.array([[5, 6],
               [7, 8]])

print(np.concatenate([t1, t2], axis=0))
print(np.concatenate([t1, t2], axis=1))
