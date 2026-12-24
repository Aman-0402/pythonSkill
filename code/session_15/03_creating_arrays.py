# Step 3: Creating arrays
# Session 15: NumPy Basics


# ==== From a list ====
# - A list of numbers makes a 1D array (a row).
# - A list of lists makes a 2D array (a table with rows and columns).
# - Printing an array shows the numbers without commas.

# ---- Example ----
import numpy as np

a = np.array([10, 20, 30, 40])
print(a)

b = np.array([[1, 2, 3],
              [4, 5, 6]])
print(b)

# ==== Ready-made arrays ====
# arange vs linspace: arange(start, stop, step) is told the step and the stop is not
# included. linspace(start, stop, count) is told how many numbers and the stop is
# included.

# ---- Example ----
import numpy as np

print(np.zeros(5))
print(np.ones((2, 3)))
print(np.full((2, 2), 7))
print(np.arange(0, 10, 2))
print(np.linspace(0, 1, 5))
print(np.eye(3))
