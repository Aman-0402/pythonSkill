# Step 6: dtype: the data type
# Session 15: NumPy Basics


# ==== dtype: the data type ====
# All items in an array share one type, called the dtype. This is what makes arrays fast
# and compact.
# Whole numbers: int64 or int32?: On most computers np.array([1, 2, 3]).dtype is int64.
# In the browser version of Python used by these boxes it can show int32. Both are whole
# numbers. To be sure, ask for the type you want with dtype=.

# ---- Example ----
import numpy as np

print(np.array([1.5, 2.5, 3.5]).dtype)
print(np.array([True, False]).dtype)
print(np.array(["cat", "horse"]).dtype)
print(np.array([1, 2, 3], dtype=np.int8).dtype)
print(np.array([1, 2, 3], dtype=np.float64).dtype)
