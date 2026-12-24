# Step 8: Titles, size and saving
# Session 24: Seaborn


# ==== Titles, size and saving ====
# - sns.set_theme(style="whitegrid", palette="Set2", font_scale=1.1): choose the
#   background ("darkgrid", "white", "ticks"), the colours and the text size.
# - ax=axes[0] tells a Seaborn chart which panel to draw in. That is how you place
#   several Seaborn charts on one figure.
# - The Matplotlib tools still work on top: set_title, suptitle, savefig, figsize.
# Colour choices: Use a colour for a reason: one colour for one thing. palette="Set2",
# "deep" and "colorblind" are safe starting points; keep red and green apart, because
# many people cannot tell them apart.

# ---- Example ----
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
n = 60
hours = rng.uniform(1, 8, n).round(1)
df = pd.DataFrame({"city": rng.choice(["Delhi", "Mumbai", "Pune"], n), "hours": hours})
df["marks"] = (35 + hours * 6 + rng.normal(0, 6, n)).clip(0, 100).round(0)

sns.set_theme(style="whitegrid", palette="Set2", font_scale=1.1)

fig, axes = plt.subplots(1, 2, figsize=(11, 4))
sns.boxplot(data=df, x="city", y="marks", ax=axes[0])
axes[0].set_title("Spread of marks")
sns.scatterplot(data=df, x="hours", y="marks", hue="city", ax=axes[1])
axes[1].set_title("Hours and marks")
fig.suptitle("Class overview")
plt.tight_layout()
fig.savefig("overview.png", dpi=150)
plt.show()
