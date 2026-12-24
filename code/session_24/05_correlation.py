# Step 5: Correlation
# Session 24: Seaborn


# ==== Correlation ====
# Correlation is a number between -1 and +1 that says how strongly two numbers move
# together.
# - a.corr(b) gives the correlation of two columns.
# - df.corr() gives a table of every pair. The diagonal is always 1 (a column against
#   itself).
# - The table is symmetric: hours against marks equals marks against hours.
# - With text columns in the table use df.corr(numeric_only=True).
# Correlation is not cause: Two things moving together does not prove one causes the
# other. Ice-cream sales and sunburn rise together because of the summer, not because
# ice cream burns you. Correlation only measures a straight-line relationship, too: a
# perfect curve can show a value near 0.

# ---- Example ----
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
n = 60
hours = rng.uniform(1, 8, n).round(1)
df = pd.DataFrame({
    "hours":  hours,
    "absent": rng.integers(0, 10, n),
})
df["marks"] = (35 + hours * 6 - df["absent"] * 1.5 + rng.normal(0, 6, n)).clip(0, 100).round(0)

print(df["hours"].corr(df["marks"]).round(2))
print(df["absent"].corr(df["marks"]).round(2))
print()
print(df.corr().round(2))
