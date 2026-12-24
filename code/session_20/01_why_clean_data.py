# Step 1: Why clean data?
# Session 20: Data Cleaning


# ==== Why clean data? ====
# Real data is messy: blanks, the same row twice, numbers stored as text, " delhi " and
# "Delhi" meaning the same city. Analysts spend a big part of their time on cleaning,
# because wrong data gives wrong answers, however clever the analysis.
# The messy table we will clean in this lesson. Run it and look for the problems
# yourself first.
# - Student Name and City have spaces and mixed capitals.
# - Row 0 and row 3 look identical (Aman), and so do rows 2 and 7 (Neha).
# - Age is object (text), not a number.
# - Maths has missing values.
# - The column names have capitals and a space (Student Name), which is awkward to type.
# Always work on a copy: Keep the original safe: clean = df.copy() and then change
# clean. If you make a mistake, you can start again from df.

# ---- Example ----
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "Student Name": ["Aman", "ankit ", "Neha", "Aman", "ROHIT", "Priya", "Sana", "Neha"],
    "City":   [" delhi", "Mumbai", "DELHI", " delhi", "pune", "Mumbai", None, "DELHI"],
    "Age":    ["20", "22", "21", "20", "23", "20", "22", "21"],
    "Maths":  [85, 90, np.nan, 85, 92, 66, np.nan, np.nan],
    "Science": [78, 88, 70, 78, 95, 70, 81, 70],
})
print(df)
print()
df.info()
