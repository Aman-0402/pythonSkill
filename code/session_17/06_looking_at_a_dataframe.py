# Step 6: Looking at a DataFrame
# Session 17: Pandas Introduction


# ==== Looking at a DataFrame ====
# - head and tail are the first thing to run on any new data.
# - describe skips the text column and summarises the numbers.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha", "Rohit", "Sara", "Tara"],
    "maths":   [85, 70, 92, 55, 78, 66],
    "science": [90, 65, 88, 60, 82, 71],
})

print(df.head(3))
print(df.tail(2))
print(df.describe())
