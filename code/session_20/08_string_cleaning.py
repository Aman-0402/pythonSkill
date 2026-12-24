# Step 8: String cleaning
# Session 20: Data Cleaning


# ==== String cleaning ====
# The .str methods work on a whole column, just like the string methods from lesson 3.

# ---- Example ----
import pandas as pd

city = pd.Series([" delhi", "Mumbai ", "DELHI", "pune", "  Mumbai"])

print(city.str.strip())
print()
print(city.str.strip().str.title())
print()
print(city.str.strip().str.title().value_counts())
