# Step 1: Load and take a first look
# Session 26: Capstone, Part 1: Choose and Clean


# ==== Load and take a first look ====
# On your computer you load your file with read_csv. Always keep the raw file untouched
# in its own folder and do all cleaning in code, so the work can be repeated. The
# capstone folder in Practice files (on the Contents page) has this layout ready, with
# the shop data and a starter notebook.
# On this website we build the raw table with our generator, then take the same first
# look. Write down every problem you spot.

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

raw_orders = make_orders()

print(raw_orders.shape)
print()
print("blanks per column")
print(raw_orders.isna().sum()[lambda s: s > 0])
print()
print("duplicate rows:", raw_orders.duplicated().sum())
print()
print("cities:", sorted(raw_orders["city"].unique()))
print()
print("biggest quantities:", sorted(raw_orders["qty"], reverse=True)[:4])
