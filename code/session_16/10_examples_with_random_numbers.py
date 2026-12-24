# Step 10: Examples with random numbers
# Session 16: NumPy Operations


# ==== Random marks table ====

# ---- Example ----
import numpy as np

rng = np.random.default_rng(1)
marks = rng.integers(35, 101, size=(4, 3))

print(marks.shape)
print(marks.min() >= 35, marks.max() <= 100)
print(marks.mean(axis=0).shape)
