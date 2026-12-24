# Step 3: Filling missing values
# Session 20: Data Cleaning


# ==== Filling missing values ====
# fillna replaces the blanks. What you fill with depends on the data.
# - ffill() copies the previous value forward.
# - bfill() copies the next value backward.
# - interpolate() draws a straight line between the known values (30, 31, 32, 33).
# Filling is a decision: Filling hides a gap with a guess. Filling a missing marks with
# 0 makes the average smaller; filling with the mean keeps it. Think about what the
# blank means before you choose, and tell people what you did.

# ---- Example ----
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Neha", "Rohit", "Priya"],
    "maths": [85, np.nan, 78, np.nan, 66],
    "city":  ["Delhi", "Mumbai", None, "Pune", "Delhi"],
})

print(df["maths"].fillna(0))
print()
print(df["maths"].fillna(df["maths"].mean()))
print()
print(df["maths"].fillna(df["maths"].median()))
print()
print(df["city"].fillna("Unknown"))
print()
print(df["city"].fillna(df["city"].mode()[0]))

# ---- Example ----
import numpy as np
import pandas as pd

temp = pd.Series([30, np.nan, np.nan, 33, np.nan, 35])
print(temp.ffill())
print()
print(temp.bfill())
print()
print(temp.interpolate())
