# Step 5: Creating a DataFrame in other ways
# Session 17: Pandas Introduction


# ==== A list of dictionaries (one per row) ====
# This matches how data often arrives: each record is a dictionary.
# Rohit has no age, so pandas fills the gap with NaN (not a number): the sign of a
# missing value.

# ---- Example ----
import pandas as pd

rows = [
    {"name": "Aman",  "city": "Delhi", "age": 21},
    {"name": "Neha",  "city": "Pune",  "age": 23},
    {"name": "Rohit", "city": "Goa"},
]

df = pd.DataFrame(rows)
print(df)
