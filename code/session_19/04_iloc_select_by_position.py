# Step 4: iloc: select by position
# Session 19: Selecting and Filtering


# ==== iloc: select by position ====
# df.iloc[rows, columns] picks by position: 0 is the first row, 0 is the first column.
# It works the same way as list slicing: the end is not included.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha", "Rohit", "Priya", "Sana"],
    "city":    ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune"],
    "maths":   [85, 90, 78, 92, 66, 74],
    "science": [78, 88, 70, 95, 70, 81],
})

print(df.iloc[0])
print()
print(df.iloc[0, 2])
print()
print(df.iloc[1:3])
print()
print(df.iloc[:, [0, 2]])
print()
print(df.iloc[-1])
print()
print(df.iloc[0:2, 0:2])
