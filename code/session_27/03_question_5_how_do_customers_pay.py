# Step 3: Question 5: how do customers pay?
# Session 27: Capstone, Part 2: Analyse and Visualise


# ==== Question 5: how do customers pay? ====
# Insight: about half of the orders are paid by UPI, then Card, then Cash, and UPI is
# the top method in every city, though the mix changes (Cash is about 29% in Mumbai but
# about 9% in Pune). div(..., axis=0) turned the counts into row percentages so the
# cities (with different sizes) can be compared fairly.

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

pay = orders["payment"].value_counts()
share = (pay / pay.sum() * 100).round(1)
print(share)

by_city = orders.pivot_table(index="city", columns="payment", values="order_id", aggfunc="count", fill_value=0)
print()
print((by_city.div(by_city.sum(axis=1), axis=0) * 100).round(0))

fig, axes = plt.subplots(1, 2, figsize=(11, 4))
axes[0].pie(pay, labels=pay.index, autopct="%1.0f%%", startangle=90)
axes[0].set_title("Payment methods")
by_city.plot(kind="bar", ax=axes[1])
axes[1].set_title("Orders by city and payment")
plt.sca(axes[1])
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
