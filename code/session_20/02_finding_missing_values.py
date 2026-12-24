# Step 2: Finding missing values
# Session 20: Data Cleaning


# ==== Finding missing values ====
# In pandas a missing value is NaN (or None in text columns). We met isna last lesson;
# here are the questions you will ask most.

# ---- Example ----
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Neha", "Rohit"],
    "maths": [85, np.nan, 78, np.nan],
    "city":  ["Delhi", "Mumbai", None, "Pune"],
})

print(df.isna().sum())
print()
print(df.isna().mean().round(2))
print()
print(df[df["maths"].isna()])
print()
print(df.notna().sum())
print()
print(df[df.isna().any(axis=1)])
