# Step 13: Maths on arrays
# Session 15: NumPy Basics


# ==== Maths on arrays ====

# ---- Example ----
import numpy as np

marks = np.array([45, 82, 67, 91, 38, 74])

print(marks.sum())
print(marks.mean())
print(marks.max(), marks.min())
print(marks.argmax())
print(np.sort(marks))

# ==== axis: rows or columns ====
# On a 2D array, axis=0 works down the columns and axis=1 works across the rows.
# - axis=0 collapses the rows, so you get one answer per column: [5 7 9].
# - axis=1 collapses the columns, so you get one answer per row: [ 6 15].

# ---- Example ----
import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])

print(a.sum())
print(a.sum(axis=0))
print(a.sum(axis=1))
print(a.mean(axis=0))
