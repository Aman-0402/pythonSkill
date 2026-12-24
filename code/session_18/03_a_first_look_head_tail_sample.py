# Step 3: A first look: head, tail, sample
# Session 18: Loading and Inspecting Data


# ==== A first look: head, tail, sample ====
# Never print a whole big table. Look at a few rows first.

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

print(df.head())
print()
print(df.head(2))
print()
print(df.tail(2))
