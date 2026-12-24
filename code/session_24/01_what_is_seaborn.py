# Step 1: What is Seaborn?
# Session 24: Seaborn


# ==== What is Seaborn? ====
# Seaborn is a chart library built on top of Matplotlib. It makes good-looking
# statistical charts in one line, and it works directly with DataFrames: you give the
# table and the column names.
# By convention we import it as sns, together with pyplot.
# Seaborn in the Try it boxes: The first Seaborn box installs it from the internet (a
# few extra seconds). Charts appear under the output. On your own computer end with
# plt.show(). Seaborn's example data sets are downloaded from the internet, so here we
# make our own data instead.
# The table we will use in this lesson: 60 students with a city, the hours they study,
# and their marks. It is made with a seeded random generator, so it is the same every
# time.

# ---- Example ----
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
n = 60
hours = rng.uniform(1, 8, n).round(1)
df = pd.DataFrame({
    "city":    rng.choice(["Delhi", "Mumbai", "Pune"], n),
    "gender":  rng.choice(["F", "M"], n),
    "hours":   hours,
    "absent":  rng.integers(0, 10, n),
})
df["marks"] = (35 + hours * 6 - df["absent"] * 1.5 + rng.normal(0, 6, n)).clip(0, 100).round(0)

print(df.head())
print()
print(df.shape)
print(df.describe().round(1))
