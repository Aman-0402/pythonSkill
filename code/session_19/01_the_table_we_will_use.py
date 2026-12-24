# Step 1: The table we will use
# Session 19: Selecting and Filtering


# ==== The table we will use ====
# In this lesson we choose parts of a table: some columns, some rows, rows that match a
# rule. Every example uses this small table of students. Run it once and look at it.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha", "Rohit", "Priya", "Sana"],
    "city":    ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune"],
    "age":     [20, 22, 21, 23, 20, 22],
    "maths":   [85, 90, 78, 92, 66, 74],
    "science": [78, 88, 70, 95, 70, 81],
})
print(df)
