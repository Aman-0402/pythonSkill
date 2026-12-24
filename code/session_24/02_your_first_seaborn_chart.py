# Step 2: Your first Seaborn chart
# Session 24: Seaborn


# ==== Your first Seaborn chart ====
# - sns.set_theme() gives every chart a cleaner look (light grid, nicer colours). Call
#   it once at the top.
# - The pattern is always the same: data=df (the table) and the column names as text:
#   x="marks".
# - Seaborn draws on Matplotlib, so plt.title, plt.xlabel and plt.savefig all still
#   work.

# ---- Example ----
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
n = 60
hours = rng.uniform(1, 8, n).round(1)
df = pd.DataFrame({
    "city":   rng.choice(["Delhi", "Mumbai", "Pune"], n),
    "hours":  hours,
    "absent": rng.integers(0, 10, n),
})
df["marks"] = (35 + hours * 6 - df["absent"] * 1.5 + rng.normal(0, 6, n)).clip(0, 100).round(0)

sns.set_theme()
sns.histplot(data=df, x="marks", bins=10)
plt.title("Marks of 60 students")
plt.show()
