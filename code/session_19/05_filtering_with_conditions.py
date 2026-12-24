# Step 5: Filtering with conditions
# Session 19: Selecting and Filtering


# ==== Filtering with conditions ====
# The most useful trick in pandas: put a condition inside the brackets and get only the
# rows where it is True.
# - df["maths"] > 80 makes a column of True / False, one per row. It is called a mask.
# - df[mask] keeps only the rows where the mask is True.
# - Usually we write it in one line: df[df["maths"] > 80]. Read it as "df, where maths
#   is above 80".
# - The comparison operators are the ones you know: ==, !=, >, <, >=, <=.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha", "Rohit", "Priya", "Sana"],
    "city":    ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune"],
    "maths":   [85, 90, 78, 92, 66, 74],
})

mask = df["maths"] > 80
print(mask)
print()
print(df[mask])
print()
print(df[df["city"] == "Delhi"])

# ==== Rows and columns together ====
# loc accepts a condition for the rows and column names for the columns.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha", "Rohit", "Priya", "Sana"],
    "city":    ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune"],
    "maths":   [85, 90, 78, 92, 66, 74],
})

print(df.loc[df["maths"] > 80, ["name", "maths"]])
print()
print(df.loc[df["city"] == "Pune", "name"])

# ==== and, or, not: use & | ~ ====
# To combine conditions you cannot use and, or, not. Use the symbols below, and put
# every condition in brackets.
# Brackets are required: Write (df["a"] > 1) & (df["b"] < 5). Without the brackets, & is
# done first and you get an error. And and / or fail with ValueError: The truth value of
# a Series is ambiguous.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha", "Rohit", "Priya", "Sana"],
    "city":    ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune"],
    "maths":   [85, 90, 78, 92, 66, 74],
    "science": [78, 88, 70, 95, 70, 81],
})

print(df[(df["maths"] > 80) & (df["science"] > 80)])
print()
print(df[(df["city"] == "Delhi") | (df["city"] == "Pune")])
print()
print(df[~(df["city"] == "Delhi")])
