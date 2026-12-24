# Step 2: Steps 2 and 3: structure
# Session 25: Exploratory Data Analysis (EDA)


# ==== Steps 2 and 3: structure ====
# - 308 rows, 9 columns. Small enough to look at in full.
# - date is a real date type, qty, price and discount are whole numbers.
# - payment and rating have fewer than 308 values: some are missing.
# - rating is float64 because it contains NaN.
# Write notes as you go: Keep a running list of findings and to-do fixes. Here: "payment
# and rating have blanks", "check city spelling", "check the duplicates".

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

print("Rows and columns:", orders.shape)
print()
orders.info()
print()
print(orders.head(3))
print()
print(orders.tail(3))
