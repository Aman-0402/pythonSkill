# Step 8: Adding, changing and removing columns
# Session 17: Pandas Introduction


# ==== Adding, changing and removing columns ====
# - Assign to a new column name to add a column.
# - The maths is done on the whole columns at once, like NumPy.
# - Assigning to an old name changes that column.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha"],
    "maths":   [85, 70, 92],
    "science": [90, 65, 88],
})

df["total"] = df["maths"] + df["science"]
df["average"] = df["total"] / 2
df["passed"] = df["average"] >= 75
print(df)

# ==== Rename and drop ====
# These make a new table: rename and drop give back a new DataFrame. Save it with df =
# ..., or the change is lost.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Neha"],
    "maths": [85, 70, 92],
    "temp":  [0, 0, 0],
})

df = df.rename(columns={"maths": "math_marks"})
df = df.drop(columns=["temp"])
print(df)

df = df.drop(index=[1])
print(df)

# ==== Sorting ====

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Neha", "Rohit"],
    "maths": [85, 70, 92, 55],
})

print(df.sort_values("maths"))
print(df.sort_values("maths", ascending=False).head(2))
