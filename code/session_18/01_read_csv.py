# Step 1: read_csv
# Session 18: Loading and Inspecting Data


# ==== The same thing, runnable here ====
# - The first line became the column names.
# - Every other line became a row, numbered 0, 1, 2 ...
# - Empty places in the file became NaN (not a number, a missing value). Look at Neha's
#   science and Sana's maths.
# - pandas worked out the types for you: age is a whole number, name is text.
# File not found: If read_csv("students.csv") says FileNotFoundError, Python is looking
# in the wrong folder. Put the file next to your script, or give the full path:
# pd.read_csv(r"C:\data\students.csv"). The r before the quote stops backslashes being
# treated as escapes.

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
print(df)
print(type(df).__name__)
