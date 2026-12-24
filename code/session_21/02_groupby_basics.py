# Step 2: groupby basics
# Session 21: Grouping and Aggregation


# ==== groupby basics ====
# Read df.groupby("city")["maths"].mean() from left to right: "take df, group by city,
# look at maths, take the mean".
# The usual calculations: sum, mean, median, min, max, count, std, first, last, nunique.
# Text columns and mean: If the table has text columns, df.groupby("city").mean()
# complains in newer pandas. Choose the numbers: df.groupby("city")[["maths",
# "science"]].mean().

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "city":    ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune", "Delhi", "Mumbai"],
    "maths":   [85, 90, 78, 92, 66, 74, 81, 95],
    "science": [78, 88, 70, 95, 70, 81, 79, 91],
})

print(df.groupby("city")["maths"].mean())
print()
print(df.groupby("city")["maths"].max())
print()
print(df.groupby("city").mean())
print()
print(df.groupby("city").size())

# ==== Several columns at once ====

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "city":    ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune", "Delhi", "Mumbai"],
    "maths":   [85, 90, 78, 92, 66, 74, 81, 95],
    "science": [78, 88, 70, 95, 70, 81, 79, 91],
})

print(df.groupby("city")[["maths", "science"]].mean())
print()
print(df.groupby("city")[["maths", "science"]].sum())
