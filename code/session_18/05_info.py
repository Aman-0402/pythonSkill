# Step 5: info()
# Session 18: Loading and Inspecting Data


# ==== info() ====
# df.info() is the best one-glance health check. It prints (it does not return a table).
# How to read it:
# - RangeIndex: 6 entries means 6 rows.
# - Data columns (total 5 columns): 5 columns.
# - Non-Null Count is how many values are not missing. maths has 5 of 6, so one is
#   missing. science also has 5 of 6.
# - Dtype is the type: int64 whole numbers, float64 decimals, object (text).
# - The last line is how much memory the table uses.
# Spot the problems fast: Look at Non-Null Count (any column with fewer than the number
# of rows has gaps) and at Dtype (a column that should be a number but says object
# usually has stray text in it, like the - we saw earlier).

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

df.info()
