# Step 5: Aggregation
# Session 16: NumPy Operations


# ==== Aggregation ====
# Aggregation squeezes many numbers into one (or a few). You met sum and mean. Here are
# the rest.
# Mean or median?: One huge number pulls the mean up, but barely moves the median. For
# [1, 2, 3, 4, 1000] the mean is 202 and the median is 3.

# ---- Example ----
import numpy as np

marks = np.array([45, 82, 67, 91, 38, 74, 88, 59])

print("sum   :", marks.sum())
print("mean  :", marks.mean())
print("median:", np.median(marks))
print("min   :", marks.min())
print("max   :", marks.max())
print("range :", marks.max() - marks.min())
print("std   :", round(marks.std(), 2))
print("90th percentile:", np.percentile(marks, 90))

# ---- Example ----
import numpy as np

a = np.array([1, 2, 3, 4, 1000])
print(a.mean())
print(np.median(a))
