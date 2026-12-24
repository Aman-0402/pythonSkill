# Step 7: Missing values and repeats
# Session 18: Loading and Inspecting Data


# ==== How many values are missing? ====
# - df.isna() is a table of True / False: True where a value is missing.
# - .sum() adds the Trues (a True counts as 1), giving missing values per column.
# - A second .sum() gives the total for the whole table.

# ---- Example ----
import io
import pandas as pd

text = """name,city,age,maths,science
Aman,Delhi,20,85,78
Ankit,Mumbai,22,90,88
Neha,Delhi,21,78,
Rohit,Pune,23,92,95
Priya,Mumbai,20,66,70
Sana,Pune,22,,81
"""
df = pd.read_csv(io.StringIO(text))

print(df.isna())
print()
print(df.isna().sum())
print()
print(df.isna().sum().sum())

# ==== unique, nunique and value_counts ====

# ---- Example ----
import io
import pandas as pd

text = """name,city,age,maths,science
Aman,Delhi,20,85,78
Ankit,Mumbai,22,90,88
Neha,Delhi,21,78,
Rohit,Pune,23,92,95
Priya,Mumbai,20,66,70
Sana,Pune,22,,81
"""
df = pd.read_csv(io.StringIO(text))

print(df["city"].unique())
print(df["city"].nunique())
print(df["city"].value_counts())
print()
print(df["age"].value_counts().sort_index())
