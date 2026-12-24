# Step 3: agg: several calculations at once
# Session 21: Grouping and Aggregation


# ==== agg: several calculations at once ====
# - agg(["min", "max", "mean"]) gives one column per calculation.
# - A dictionary {"maths": "mean", "science": ["min", "max"]} picks a different
#   calculation for each column.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "city":    ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune", "Delhi", "Mumbai"],
    "maths":   [85, 90, 78, 92, 66, 74, 81, 95],
    "science": [78, 88, 70, 95, 70, 81, 79, 91],
})

print(df.groupby("city")["maths"].agg(["min", "max", "mean", "count"]))
print()
print(df.groupby("city").agg({"maths": "mean", "science": ["min", "max"]}))

# ==== Named aggregation: your own column names ====
# The form new_name=("column", "calculation") gives clean, readable result columns. This
# is the style most analysts prefer.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "city":    ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune", "Delhi", "Mumbai"],
    "maths":   [85, 90, 78, 92, 66, 74, 81, 95],
    "science": [78, 88, 70, 95, 70, 81, 79, 91],
})

report = df.groupby("city").agg(
    students=("maths", "count"),
    avg_maths=("maths", "mean"),
    best_science=("science", "max"),
).round(1)

print(report)
