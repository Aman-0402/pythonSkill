# Step 9: Missing values (NaN)
# Session 17: Pandas Introduction


# ==== Missing values (NaN) ====
# Real data has gaps. pandas shows a gap as NaN (or None).
# - isna() gives True where a value is missing.
# - isna().sum() counts the gaps.
# - mean() skips the NaN values. The mean here is (85 + 92) / 2.

# ---- Example ----
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Neha"],
    "maths": [85, np.nan, 92],
})

print(df)
print(df.isna())
print(df["maths"].isna().sum())
print(df["maths"].mean())

# ==== Fill or drop ====

# ---- Example ----
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Neha"],
    "maths": [85, np.nan, 92],
})

print(df.fillna(0))
print(df["maths"].fillna(df["maths"].mean()))
print(df.dropna())
