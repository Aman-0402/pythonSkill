# Step 4: The four kinds of join (how=)
# Session 22: Sorting, Merging and Joining


# ==== The four kinds of join (how=) ====
# Where there is no match, the missing side is filled with NaN. In the output above,
# left shows Rohit with NaN marks, and outer also shows id 5 with NaN for the name.
# Left join is the everyday one: When in doubt, use how="left": your main table stays
# complete, and you add information to it. Then check which rows got NaN.

# ---- Example ----
import pandas as pd

students = pd.DataFrame({"id": [1, 2, 3, 4], "name": ["Aman", "Ankit", "Neha", "Rohit"]})
marks = pd.DataFrame({"id": [1, 2, 3, 5], "maths": [85, 90, 78, 60]})

for how in ["inner", "left", "right", "outer"]:
    print("how =", how)
    print(pd.merge(students, marks, on="id", how=how))
    print()
