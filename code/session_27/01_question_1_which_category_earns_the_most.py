# Step 1: Question 1: which category earns the most?
# Session 27: Capstone, Part 2: Analyse and Visualise


# ==== Question 1: which category earns the most? ====
# Insight: the category with the most orders (Stationery) is not the category with the
# most money (Gadgets). Counts and revenue answer different questions, so always show
# both.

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

def clean_orders(raw):
    df = raw.copy()
    df = df.drop_duplicates()
    df["city"] = df["city"].str.strip().str.title()
    df["payment"] = df["payment"].fillna("Unknown")
    df = df[df["qty"] <= 20]
    df["amount"] = df["qty"] * df["price"] * (1 - df["discount"] / 100)
    df["month"] = df["date"].dt.strftime("%Y-%m")
    df["weekday"] = df["date"].dt.day_name()
    return df.reset_index(drop=True)

import matplotlib.pyplot as plt

orders = clean_orders(make_orders())

cat = orders.groupby("category").agg(
    orders=("order_id", "count"),
    revenue=("amount", "sum"),
).sort_values("revenue", ascending=False)
cat["revenue_share_%"] = (cat["revenue"] / cat["revenue"].sum() * 100).round(1)
cat["order_share_%"] = (cat["orders"] / cat["orders"].sum() * 100).round(1)
print(cat.round(0))

fig, axes = plt.subplots(1, 2, figsize=(11, 4))
axes[0].bar(cat.index, cat["orders"], color="#2563eb")
axes[0].set_title("Number of orders")
axes[1].bar(cat.index, cat["revenue"], color="#10b981")
axes[1].set_title("Revenue (Rs)")
plt.tight_layout()
plt.show()

best_rev = cat["revenue"].idxmax()
best_cnt = cat["orders"].idxmax()
print()
print(f"Most revenue: {best_rev} ({cat.loc[best_rev, 'revenue_share_%']}% of the money, {cat.loc[best_rev, 'order_share_%']}% of the orders)")
print(f"Most orders:  {best_cnt} ({cat.loc[best_cnt, 'order_share_%']}% of the orders, {cat.loc[best_cnt, 'revenue_share_%']}% of the money)")
