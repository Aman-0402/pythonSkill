# Step 4: Size and column names
# Session 18: Loading and Inspecting Data


# ==== Size and column names ====
# Why are maths and science decimals?: A column that has a NaN cannot be stored as whole
# numbers, so pandas makes it float64 (85.0, 90.0 ...). age has no missing values, so it
# stays int64.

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

print(df.shape)
print(len(df))
print(df.columns)
print(list(df.columns))
print(df.index)
print(df.dtypes)
