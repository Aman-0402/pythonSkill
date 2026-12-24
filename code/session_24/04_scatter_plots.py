# Step 4: Scatter plots
# Session 24: Seaborn


# ==== Scatter plots ====
# The dots rise from left to right: students who study more tend to score more. Now the
# real strength of Seaborn: show a third thing with colour and a fourth with size.
# - hue="city" colours the dots by city and adds a legend.
# - size="absent" makes the dots bigger for more absences; sizes=(30, 200) sets the
#   smallest and biggest.
# - alpha=0.8 makes the dots slightly see-through where they overlap.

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
sns.scatterplot(data=df, x="hours", y="marks")
plt.title("Study hours and marks")
plt.show()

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
sns.scatterplot(data=df, x="hours", y="marks", hue="city", size="absent", sizes=(30, 200), alpha=0.8)
plt.title("Hours, marks, city and days absent")
plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.show()
