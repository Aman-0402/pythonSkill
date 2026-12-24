# Step 2: Exporting to Excel
# Session 28: Presentation and Reporting


# ==== Exporting to Excel ====
# An Excel workbook is better for people who work in Excel: several sheets in one file.
# Use ExcelWriter and write each table to its own sheet. (Needs the openpyxl package:
# pip install openpyxl.)
# - with pd.ExcelWriter("report.xlsx") as writer: opens one workbook; every
#   to_excel(writer, sheet_name=...) adds a sheet; the file is saved when the with block
#   ends.
# - .to_frame("revenue") turns a Series into a one-column table with a column name.
# - pd.read_excel(file, sheet_name=None) reads all the sheets back, as a dictionary.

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

import io
import openpyxl

orders = clean_orders(make_orders())

by_category = orders.groupby("category")["amount"].sum().round(0).sort_values(ascending=False)
by_city = orders.groupby("city")["amount"].sum().round(0).sort_values(ascending=False)
by_month = orders.groupby("month")["amount"].sum().round(0)

file = io.BytesIO()                       # on your computer: a name like "report.xlsx"
with pd.ExcelWriter(file) as writer:
    by_category.to_frame("revenue").to_excel(writer, sheet_name="By category")
    by_city.to_frame("revenue").to_excel(writer, sheet_name="By city")
    by_month.to_frame("revenue").to_excel(writer, sheet_name="By month")
    orders.to_excel(writer, sheet_name="Data", index=False)

file.seek(0)
book = pd.read_excel(file, sheet_name=None)
print("sheets:", list(book))
print(book["By category"])
print("data rows:", len(book["Data"]))
