# Step 4: Dropping missing values
# Session 20: Data Cleaning


# ==== Dropping missing values ====
# Fill or drop?: Few blanks and plenty of rows: dropping is fine. Many blanks, or each
# row is precious: fill them. A column that is mostly blank is often better dropped
# entirely.

# ---- Example ----
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha", "Rohit"],
    "maths":   [85, np.nan, 78, np.nan],
    "science": [78, 88, np.nan, np.nan],
})

print(df.dropna())
print()
print(df.dropna(how="all", subset=["maths", "science"]))
print()
print(df.dropna(subset=["maths"]))
print()
print(df.dropna(thresh=2))
print()
print(df.dropna(axis=1))
