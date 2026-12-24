# Step 6: Fixing data types
# Session 20: Data Cleaning


# ==== Fixing data types ====
# A column of numbers stored as text cannot be added, averaged or compared properly.
# Check df.dtypes and convert.
# The sum of the text "20" "22" "21" is the text "202221". After astype(int) the sum is
# a real 63.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({"age": ["20", "22", "21"], "fee": ["1,000", "1,500", "1,200"]})
print(df.dtypes)
print(df["age"].sum())          # joins the text!
print()

df["age"] = df["age"].astype(int)
print(df["age"].sum())
print(df["age"].mean())
