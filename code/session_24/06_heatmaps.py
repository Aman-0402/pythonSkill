# Step 6: Heatmaps
# Session 24: Seaborn


# ==== Heatmaps ====
# A heatmap colours every cell of a table by its value. The classic use: draw the
# correlation table so the strong relationships jump out.
# Read it: the deep red cell where hours meets marks is a strong positive link; the blue
# cell for absent and marks is a negative one; the diagonal is always 1.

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

corr = df.corr(numeric_only=True)

sns.set_theme()
sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1, fmt=".2f")
plt.title("Correlation heatmap")
plt.show()
