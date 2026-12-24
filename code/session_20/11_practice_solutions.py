# Worked answers for the practice of session 20: Data Cleaning
# Show these after the class has tried.

# ==== Exercise 1 ====
# fill the missing prices with the average price, then print the table
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "item":  ["pen", "book", "bag", "ruler"],
    "price": [5, np.nan, 800, np.nan],
})

df["price"] = df["price"].fillna(df["price"].mean())
print(df)

# ==== Exercise 2 ====
# clean the names (strip, title case) and then remove the duplicate rows
import pandas as pd

df = pd.DataFrame({"name": ["aman", "Aman ", " ANKIT", "Ankit", "Neha"]})

df["name"] = df["name"].str.strip().str.title()
df = df.drop_duplicates()
print(df)

# ==== Exercise 3 ====
# turn the "fee" column into numbers (remove the commas) and print the total
import pandas as pd

df = pd.DataFrame({"fee": ["1,000", "1,500", "1,200"]})

df["fee"] = df["fee"].str.replace(",", "").astype(int)
print(df["fee"].sum())

# ==== Exercise 4 ====
# tidy these column names (lower case, no spaces, underscores) and print them
import pandas as pd

df = pd.DataFrame({"First Name": ["Aman"], " Total Marks ": [85], "CITY": ["Delhi"]})

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print(list(df.columns))
