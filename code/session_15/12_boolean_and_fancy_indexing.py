# Step 12: Boolean and fancy indexing
# Session 15: NumPy Basics


# ==== Boolean and fancy indexing ====
# A comparison on an array gives an array of True and False. Use it as a filter.
# Use & and |, with brackets: Combine conditions with & (and) and | (or), and put each
# condition in brackets. The words and and or do not work on whole arrays.

# ---- Example ----
import numpy as np

marks = np.array([45, 82, 67, 91, 38, 74])

passed = marks >= 50
print(passed)
print(marks[passed])
print(marks[marks > 80])
print(marks[(marks > 40) & (marks < 80)])

# ==== Fancy indexing: a list of positions ====
# Unlike a slice, fancy and boolean indexing give a copy, not a view.

# ---- Example ----
import numpy as np

a = np.array([10, 20, 30, 40, 50])
print(a[[0, 2, 4]])
print(a[[4, 0]])

b = np.arange(12).reshape(3, 4)
print(b[[0, 2]])
