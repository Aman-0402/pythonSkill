# Step 6: isin, between and text filters
# Session 19: Selecting and Filtering


# ==== isin: one of several ====
# isin([...]) is the short way to write many == joined by |. Put ~ in front for "not one
# of these".

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name": ["Aman", "Ankit", "Neha", "Rohit", "Priya", "Sana"],
    "city": ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune"],
})

print(df[df["city"].isin(["Delhi", "Pune"])])
print()
print(df[~df["city"].isin(["Delhi", "Pune"])])

# ==== between: a range ====
# between(75, 90) is the same as (maths >= 75) & (maths <= 90). Both ends are included.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Neha", "Rohit", "Priya", "Sana"],
    "maths": [85, 90, 78, 92, 66, 74],
})

print(df[df["maths"].between(75, 90)])
