# Step 5: Different key names, several keys, repeated names
# Session 22: Sorting, Merging and Joining


# ==== left_on and right_on ====
# When the key has a different name in each table, use left_on and right_on. Both
# columns are kept, so drop the extra one.

# ---- Example ----
import pandas as pd

students = pd.DataFrame({"student_id": [1, 2, 3], "name": ["Aman", "Ankit", "Neha"]})
marks = pd.DataFrame({"sid": [1, 2, 3], "maths": [85, 90, 78]})

m = pd.merge(students, marks, left_on="student_id", right_on="sid")
print(m)
print()
print(m.drop(columns="sid"))
