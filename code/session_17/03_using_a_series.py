# Step 3: Using a Series
# Session 17: Pandas Introduction


# ==== Maths and filtering ====
# A Series works like a NumPy array: maths happens on every value, and a condition works
# as a filter.
# - marks + 5 keeps the labels and adds 5 to each value.
# - marks[marks > 85] keeps only the matching rows.
# - idxmax() gives the label of the biggest value (the topper's name).

# ---- Example ----
import pandas as pd

marks = pd.Series([85, 90, 78, 92],
                  index=["Aman", "Ankit", "Neha", "Rohit"])

print(marks + 5)
print(marks[marks > 85])
print(marks.sum(), marks.mean(), marks.max())
print(marks.idxmax())
