# Step 4: value_counts
# Session 21: Grouping and Aggregation


# ==== value_counts ====
# value_counts() is a shortcut for "group by this column and count the rows".
# The last two lines of the code above give the same counts: df["city"].value_counts()
# is df.groupby("city").size() sorted from biggest to smallest.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "city":   ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune", "Delhi", "Mumbai"],
    "gender": ["M", "M", "F", "M", "F", "F", "M", "F"],
})

print(df["city"].value_counts())
print()
print(df["city"].value_counts(normalize=True).round(2))
print()
print(df["city"].value_counts(ascending=True))
print()
print(df[["city", "gender"]].value_counts())
print()
print(df.groupby("city").size())
