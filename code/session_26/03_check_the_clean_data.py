# Step 3: Check the clean data
# Session 26: Capstone, Part 1: Choose and Clean


# ==== Check the clean data ====
# Do not trust that cleaning worked: test it. An assert stops the program with an error
# when a rule is broken, which is just what we want.
# - assert condition, "message" does nothing when the condition is True, and raises
#   AssertionError: message when it is False.
# - .is_unique, .between(a, b).all(), .isin([...]).all() are handy ways to write the
#   rule.
# - Checks are cheap and catch mistakes that charts hide.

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

def check(df):
    assert df["order_id"].is_unique, "repeated order ids"
    assert not df.duplicated().any(), "duplicate rows"
    assert df["qty"].between(1, 20).all(), "qty out of range"
    assert (df["price"] > 0).all(), "price must be positive"
    assert df["discount"].isin([0, 5, 10, 20]).all(), "unknown discount"
    assert df["rating"].dropna().between(1, 5).all(), "rating out of range"
    assert set(df["city"]) == {"Delhi", "Mumbai", "Pune", "Chennai"}, "city spellings"
    assert df["payment"].notna().all(), "blank payment"
    print("all checks passed")

orders = clean_orders(make_orders())
check(orders)
