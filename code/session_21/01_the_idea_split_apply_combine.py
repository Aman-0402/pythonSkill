# Step 1: The idea: split, apply, combine
# Session 21: Grouping and Aggregation


# ==== The idea: split, apply, combine ====
# Questions like "what is the average marks per city?" or "what are the total sales per
# item?" all work the same way:
# - Split the rows into groups (one group per city).
# - Apply a calculation to each group (the average).
# - Combine the answers into one small table.
# groupby does all three in one line. It is the same as GROUP BY in SQL and a pivot
# table in Excel. Run the data below, we use it through the whole lesson.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha", "Rohit", "Priya", "Sana", "Kabir", "Isha"],
    "city":    ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune", "Delhi", "Mumbai"],
    "gender":  ["M", "M", "F", "M", "F", "F", "M", "F"],
    "maths":   [85, 90, 78, 92, 66, 74, 81, 95],
    "science": [78, 88, 70, 95, 70, 81, 79, 91],
})
print(df)
