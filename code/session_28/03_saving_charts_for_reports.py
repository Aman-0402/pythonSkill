# Step 3: Saving charts for reports
# Session 28: Presentation and Reporting


# ==== Saving charts for reports ====
# - A PNG (dpi=200) goes into Word, PowerPoint and emails.
# - An SVG or PDF stays sharp at any size, good for print.
# - Make the title the finding: "Gadgets bring half of the revenue" tells the reader
#   more than "Revenue by category".
# - Same chart, same colours across the report. One colour for one thing.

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

import os
import matplotlib.pyplot as plt

orders = clean_orders(make_orders())
rev = orders.groupby("category")["amount"].sum().sort_values()

fig, ax = plt.subplots(figsize=(7, 4))
rev.plot(kind="barh", ax=ax, color="#10b981")
ax.set_title("Gadgets bring half of the revenue")
ax.set_xlabel("Revenue (Rs)")
ax.set_ylabel("")
fig.tight_layout()

fig.savefig("revenue_by_category.png", dpi=200)
fig.savefig("revenue_by_category.svg")
print(os.path.exists("revenue_by_category.png"), os.path.exists("revenue_by_category.svg"))
plt.show()
