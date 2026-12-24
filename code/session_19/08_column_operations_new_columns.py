# Step 8: Column operations: new columns
# Session 19: Selecting and Filtering


# ==== Column operations: new columns ====
# Assign to a column name that does not exist yet and pandas creates it. Maths is done
# on the whole column at once, no loop needed.
# - df["total"] = ... adds a new column on the right.
# - Assigning to an existing name replaces that column.
# - One value (2) is copied into every row.
# - Columns of different tables line up by row label, not by position.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha"],
    "maths":   [85, 90, 78],
    "science": [78, 88, 70],
})

df["total"] = df["maths"] + df["science"]
df["average"] = df["total"] / 2
df["bonus"] = df["maths"] + 5
df["grace"] = 2
print(df)

# ==== np.where: a column from a rule ====

# ---- Example ----
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Neha", "Priya"],
    "maths": [85, 90, 78, 40],
})

df["result"] = np.where(df["maths"] >= 50, "Pass", "Fail")
print(df)
print()
print(df["result"].value_counts())
