# Step 3: Box plots
# Session 24: Seaborn


# ==== Box plots ====
# A box plot summarises a number in one small picture. It is perfect for comparing
# groups.
# How to read one box:
# - A taller box means the marks are more spread out.
# - A box that sits higher means that group scored higher.
# - If the median line is not in the middle of the box, the data is skewed to one side.
# - Dots outside the whiskers are worth a look: a typing mistake, or a really special
#   case.
# A box plot of one column only: sns.boxplot(data=df, y="marks"). Add hue="gender" to
# split each box by another column.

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
sns.boxplot(data=df, x="city", y="marks")
plt.title("Marks by city")
plt.show()

# ---- Example ----
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
n = 90
df = pd.DataFrame({
    "city":   rng.choice(["Delhi", "Mumbai", "Pune"], n),
    "gender": rng.choice(["F", "M"], n),
})
df["marks"] = rng.normal(70, 12, n).clip(0, 100).round(0)

sns.set_theme()
sns.boxplot(data=df, x="city", y="marks", hue="gender")
plt.title("Marks by city and gender")
plt.show()
