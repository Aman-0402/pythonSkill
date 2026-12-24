# Step 3: loc: select by label
# Session 19: Selecting and Filtering


# ==== loc: select by label ====
# df.loc[rows, columns] picks by label: row labels first, then column names. By default
# the row labels are 0, 1, 2 ...

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha", "Rohit", "Priya", "Sana"],
    "city":    ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune"],
    "maths":   [85, 90, 78, 92, 66, 74],
    "science": [78, 88, 70, 95, 70, 81],
})

print(df.loc[2])
print()
print(df.loc[2, "name"])
print()
print(df.loc[1:3])
print()
print(df.loc[1:3, ["name", "maths"]])
print()
print(df.loc[:, "name":"city"])
