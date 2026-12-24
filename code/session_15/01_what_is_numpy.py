# Step 1: What is NumPy?
# Session 15: NumPy Basics


# ==== What is NumPy? ====
# NumPy (Numerical Python) is a package for working with numbers in bulk. Its main tool
# is the array: a grid of numbers, all of the same type.
# - Fast: it does the loops in fast compiled code, not in slow Python.
# - Short: one line works on a million numbers at once.
# - The base of pandas, matplotlib, scikit-learn and most data science and machine
#   learning tools.
# By convention we import it with the short name np.
# NumPy in the Try it boxes: The first time a box imports NumPy, the page downloads it
# (a few seconds). After that it is quick. The browser version of Python is a little
# different from the one on your computer, so one or two outputs below (marked in the
# notes) may differ slightly.

# ---- Example ----
import numpy as np

print(np.__name__)
print(type(np.array([1, 2, 3])))
