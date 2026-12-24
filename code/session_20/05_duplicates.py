# Step 5: Duplicates
# Session 20: Data Cleaning


# ==== Duplicates ====
# - duplicated() marks a row True if an identical row appeared before. The first copy is
#   False.
# - drop_duplicates() removes rows that are exact copies in every column.
# - subset=["name"] compares only the listed columns. Aman at row 4 has different maths
#   but the same name, so it is a duplicate by name.
# - keep="first" (default) keeps the first copy, keep="last" the last, keep=False
#   removes every copy.
# Clean the text before looking for duplicates: "Delhi" and " delhi" are different to
# Python, so duplicates hide behind spaces and capitals. Clean the text first (below),
# then drop duplicates.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Aman", "Neha", "Aman"],
    "maths": [85, 90, 85, 78, 60],
})

print(df.duplicated())
print()
print(df.duplicated().sum())
print()
print(df.drop_duplicates())
print()
print(df.drop_duplicates(subset=["name"]))
print()
print(df.drop_duplicates(subset=["name"], keep="last"))
