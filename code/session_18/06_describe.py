# Step 6: describe()
# Session 18: Loading and Inspecting Data


# ==== describe() ====
# df.describe() gives a quick statistical summary of every numeric column.
# Notice count for maths is 5, not 6: describe skips missing values. That is a quick way
# to notice gaps.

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

print(df.describe())
