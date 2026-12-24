# Step 4: Step 5: one column at a time
# Session 25: Exploratory Data Analysis (EDA)


# ==== Categories: value_counts ====
# Stationery and Books make most of the orders; Gadgets are the fewest. normalize=True
# shows shares: about half the customers pay by UPI.

# ---- Example ----
import numpy as np
import pandas as pd

def make_orders(n=300, seed=11):
    rng = np.random.default_rng(seed)
    ranges = {"Stationery": (20, 150), "Books": (150, 600), "Bags": (400, 1500), "Gadgets": (500, 5000)}
    category = rng.choice(list(ranges), n, p=[0.35, 0.3, 0.2, 0.15])
    df = pd.DataFrame({
        "order_id": np.arange(1001, 1001 + n),
        "date": pd.to_datetime("2024-01-01") + pd.to_timedelta(rng.integers(0, 180, n), unit="D"),
        "city": rng.choice(["Delhi", "Mumbai", "Pune", "Chennai"], n, p=[0.35, 0.3, 0.2, 0.15]),
        "category": category,
        "qty": rng.integers(1, 6, n),
        "price": [int(rng.integers(*ranges[c])) for c in category],
        "discount": rng.choice([0, 5, 10, 20], n, p=[0.5, 0.2, 0.2, 0.1]),
        "payment": rng.choice(["UPI", "Card", "Cash"], n, p=[0.5, 0.3, 0.2]),
        "rating": rng.integers(1, 6, n).astype(float),
    })
    # make it messy, like real data
    df.loc[rng.choice(n, 25, replace=False), "rating"] = np.nan
    df.loc[rng.choice(n, 10, replace=False), "city"] = " delhi "
    df.loc[rng.choice(n, 6, replace=False), "payment"] = None
    df.loc[[7, 150], "qty"] = 500
    return pd.concat([df, df.iloc[:8]], ignore_index=True)

orders = make_orders()
df = orders.drop_duplicates().copy()
df["city"] = df["city"].str.strip().str.title()
df["payment"] = df["payment"].fillna("Unknown")
df = df[df["qty"] <= 20].copy()

print(df["category"].value_counts())
print()
print(df["payment"].value_counts(normalize=True).round(2))
print()
print(df["city"].value_counts())

# ==== Numbers: histogram and box plot ====
# - The charts lean to the left with a long tail on the right: most orders are small, a
#   few are large. We call that right-skewed.
# - So the mean is pulled up by the big orders and is bigger than the median. For skewed
#   money data the median is the better "typical" value.
# - The dots on the box plot are the large orders: real (a Gadget bought five at a
#   time), not mistakes.

# ---- Example ----
import numpy as np
import pandas as pd

def make_orders(n=300, seed=11):
    rng = np.random.default_rng(seed)
    ranges = {"Stationery": (20, 150), "Books": (150, 600), "Bags": (400, 1500), "Gadgets": (500, 5000)}
    category = rng.choice(list(ranges), n, p=[0.35, 0.3, 0.2, 0.15])
    df = pd.DataFrame({
        "order_id": np.arange(1001, 1001 + n),
        "date": pd.to_datetime("2024-01-01") + pd.to_timedelta(rng.integers(0, 180, n), unit="D"),
        "city": rng.choice(["Delhi", "Mumbai", "Pune", "Chennai"], n, p=[0.35, 0.3, 0.2, 0.15]),
        "category": category,
        "qty": rng.integers(1, 6, n),
        "price": [int(rng.integers(*ranges[c])) for c in category],
        "discount": rng.choice([0, 5, 10, 20], n, p=[0.5, 0.2, 0.2, 0.1]),
        "payment": rng.choice(["UPI", "Card", "Cash"], n, p=[0.5, 0.3, 0.2]),
        "rating": rng.integers(1, 6, n).astype(float),
    })
    # make it messy, like real data
    df.loc[rng.choice(n, 25, replace=False), "rating"] = np.nan
    df.loc[rng.choice(n, 10, replace=False), "city"] = " delhi "
    df.loc[rng.choice(n, 6, replace=False), "payment"] = None
    df.loc[[7, 150], "qty"] = 500
    return pd.concat([df, df.iloc[:8]], ignore_index=True)

import matplotlib.pyplot as plt

orders = make_orders()
df = orders.drop_duplicates().copy()
df = df[df["qty"] <= 20].copy()
df["amount"] = df["qty"] * df["price"] * (1 - df["discount"] / 100)

fig, axes = plt.subplots(1, 3, figsize=(14, 4))
axes[0].hist(df["price"], bins=20, color="#2563eb", edgecolor="white")
axes[0].set_title("Price of one item")
axes[1].hist(df["amount"], bins=20, color="#7c3aed", edgecolor="white")
axes[1].set_title("Order amount")
axes[2].boxplot(df["amount"])
axes[2].set_title("Order amount (box plot)")
plt.tight_layout()
plt.show()

print(df["amount"].describe().round(0))
print("mean:", round(df["amount"].mean()), " median:", round(df["amount"].median()))
