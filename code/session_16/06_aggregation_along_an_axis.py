# Step 6: Aggregation along an axis
# Session 16: NumPy Operations


# ==== Aggregation along an axis ====
# On a table, axis=0 gives one answer per column and axis=1 gives one answer per row.
# - sum(axis=0): the total of each subject (column).
# - sum(axis=1): the total of each student (row).
# - argmax(axis=0): which student (row number) has the top mark in each subject.

# ---- Example ----
import numpy as np

marks = np.array([[85, 90, 78],
                  [70, 65, 80],
                  [92, 88, 95],
                  [55, 60, 48]])

print(marks.sum(axis=0))
print(marks.sum(axis=1))
print(marks.mean(axis=0))
print(marks.max(axis=1))
print(marks.argmax(axis=0))
