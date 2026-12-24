# Step 7: Sorting and unique values
# Session 16: NumPy Operations


# ==== sort and argsort ====
# argsort gives the positions that would sort the array. The first one, 4, is the
# position of the smallest mark (38).

# ---- Example ----
import numpy as np

marks = np.array([45, 82, 67, 91, 38])

print(np.sort(marks))
print(np.sort(marks)[::-1])
print(np.argsort(marks))

# ==== unique and counting ====

# ---- Example ----
import numpy as np

colours = np.array(["red", "blue", "red", "green", "blue", "red"])

names, counts = np.unique(colours, return_counts=True)
print(names)
print(counts)
