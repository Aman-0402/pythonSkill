# Step 7: Three more useful charts
# Session 24: Seaborn


# ==== countplot: how many of each ====
# countplot does the counting for you (like value_counts) and draws it. No y column is
# needed.

# ---- Example ----
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
df = pd.DataFrame({
    "city":   rng.choice(["Delhi", "Mumbai", "Pune"], 60),
    "gender": rng.choice(["F", "M"], 60),
})

sns.set_theme()
sns.countplot(data=df, x="city", hue="gender")
plt.title("Students per city")
plt.show()

# ==== barplot: the average per group ====
# barplot averages the numbers in each group by default and adds a thin error bar
# showing how uncertain that average is. A tall error bar means the data is spread out
# or there are few rows.

# ---- Example ----
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
df = pd.DataFrame({"city": rng.choice(["Delhi", "Mumbai", "Pune"], 60)})
df["marks"] = rng.normal(70, 12, 60).clip(0, 100).round(0)

sns.set_theme()
sns.barplot(data=df, x="city", y="marks")
plt.title("Average marks per city (with a range)")
plt.show()
