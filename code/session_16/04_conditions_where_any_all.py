# Step 4: Conditions: where, any, all
# Session 16: NumPy Operations


# ==== Conditions: where, any, all ====
# np.where(condition, a, b) picks a where the condition is True and b where it is False.
# It is a vectorised if and else.

# ---- Example ----
import numpy as np

marks = np.array([45, 82, 67, 91, 38, 74])

result = np.where(marks >= 50, "Pass", "Fail")
print(result)

bonus = np.where(marks < 50, marks + 5, marks)
print(bonus)

# ==== any, all and counting ====
# - .any() is True if at least one item matches.
# - .all() is True if every item matches.
# - .sum() on True/False counts the matches, because True is 1.

# ---- Example ----
import numpy as np

marks = np.array([45, 82, 67, 91, 38, 74])

print((marks > 90).any())
print((marks > 30).all())
print((marks >= 50).sum())
print(np.count_nonzero(marks < 50))
