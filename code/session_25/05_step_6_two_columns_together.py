# Step 5: Step 6: two columns together
# Session 25: Exploratory Data Analysis (EDA)


# ==== Number by category ====
# A surprise worth noticing: Gadgets are the fewest orders but the biggest share of the
# money. Counting orders and counting rupees tell different stories. This is why EDA
# looks at the data from several sides.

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
df = df[df["qty"] <= 20].copy()
df["amount"] = df["qty"] * df["price"] * (1 - df["discount"] / 100)

by_cat = df.groupby("category").agg(
    orders=("order_id", "count"),
    revenue=("amount", "sum"),
    avg_order=("amount", "mean"),
).round(0).sort_values("revenue", ascending=False)
print(by_cat)
print()
by_cat["share_%"] = (by_cat["revenue"] / by_cat["revenue"].sum() * 100).round(1)
print(by_cat["share_%"])
print()
print(df.pivot_table(index="city", columns="category", values="amount", aggfunc="sum").round(0))
