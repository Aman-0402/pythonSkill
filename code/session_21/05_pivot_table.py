# Step 5: pivot_table
# Session 21: Grouping and Aggregation


# ==== pivot_table ====
# pivot_table is the Excel pivot table. You say what goes down the rows (index), what
# goes across the columns, which numbers to fill in (values) and how to combine them
# (aggfunc).
# pivot_table or groupby?: pivot_table reads like an Excel pivot table, and it is quick
# when you want a cross-table with totals.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "city":   ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune", "Delhi", "Mumbai"],
    "gender": ["M", "M", "F", "M", "F", "F", "M", "F"],
    "maths":  [85, 90, 78, 92, 66, 74, 81, 95],
})

p = pd.pivot_table(df, index="city", columns="gender", values="maths", aggfunc="mean")
print(p)
print()
print(pd.pivot_table(df, index="city", values="maths", aggfunc=["mean", "max"]))
print()
print(pd.pivot_table(df, index="city", columns="gender", values="maths",
                     aggfunc="mean", margins=True, fill_value=0).round(1))
