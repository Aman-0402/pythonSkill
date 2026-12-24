# Step 4: Writing the insights
# Session 27: Capstone, Part 2: Analyse and Visualise


# ==== Writing the insights ====
# Charts are not the finish line: the sentences are. A good insight has three parts:
# what we found (with a number), why it matters, and what to do.
# Let the code write the numbers, so they are always correct:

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


orders = clean_orders(make_orders())

rev = orders.groupby("category")["amount"].sum()
top = rev.idxmax()
top_rev_share = rev[top] / rev.sum() * 100
top_order_share = (orders["category"] == top).mean() * 100

monthly = orders.groupby("month")["amount"].sum()
upi = (orders["payment"] == "UPI").mean() * 100

print("KEY INSIGHTS")
print(f"1. {top} is {top_order_share:.0f}% of orders but {top_rev_share:.0f}% of revenue.")
print(f"2. {orders.groupby('city')['amount'].sum().idxmax()} is the biggest city by revenue.")
print(f"3. Monthly revenue ranges from Rs {monthly.min():,.0f} ({monthly.idxmin()}) to Rs {monthly.max():,.0f} ({monthly.idxmax()}).")
print(f"4. {upi:.0f}% of orders are paid by UPI.")
