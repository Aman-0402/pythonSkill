# Step 2: Selecting columns
# Session 19: Selecting and Filtering


# ==== Selecting columns ====
# Prefer df["maths"]: df.maths fails when the name has a space ("first name") or clashes
# with a pandas method (like count). df["maths"] always works.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha"],
    "city":    ["Delhi", "Mumbai", "Delhi"],
    "maths":   [85, 90, 78],
})

print(df["name"])
print(type(df["name"]).__name__)
print()
print(df[["name", "maths"]])
print(type(df[["name", "maths"]]).__name__)
print()
print(df.maths)
