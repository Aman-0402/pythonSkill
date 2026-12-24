# Step 6: Step 8: write down what you found
# Session 25: Exploratory Data Analysis (EDA)


# ==== Step 8: write down what you found ====
# EDA ends with a short written summary. Let the code print the facts, so the numbers in
# your text are never typed by hand.
# A good EDA summary has: how much data and what you removed; the most important
# numbers; two or three patterns; the problems that remain; and what to do next.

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
df["amount"] = df["qty"] * df["price"] * (1 - df["discount"] / 100)

top_cat = df.groupby("category")["amount"].sum().idxmax()
top_city = df.groupby("city")["amount"].sum().idxmax()
upi = (df["payment"] == "UPI").mean() * 100

print(f"Orders analysed: {len(df)} (removed {len(orders) - len(df)} bad or repeated rows)")
print(f"Total revenue: Rs {df['amount'].sum():,.0f}")
print(f"Typical order (median): Rs {df['amount'].median():,.0f}, average: Rs {df['amount'].mean():,.0f}")
print(f"Biggest category by revenue: {top_cat}")
print(f"Biggest city by revenue: {top_city}")
print(f"Paid by UPI: {upi:.0f}%")
print(f"Orders with no rating: {df['rating'].isna().sum()}")
