# Worked answers for the practice of session 17: Pandas Introduction
# Show these after the class has tried.

# ==== Exercise 1 ====
# make a Series of 4 city populations (any numbers) with the city names as the index, then print the biggest city
import pandas as pd


pop = pd.Series([20, 15, 12, 10], index=["Mumbai", "Delhi", "Pune", "Chennai"])
print(pop.idxmax())

# ==== Exercise 2 ====
# make a DataFrame of 3 books with columns title, author and price, then print only the books costing more than 300
import pandas as pd


books = pd.DataFrame({"title": ["Python", "Data", "Maths"], "author": ["Raj", "Sia", "Tom"], "price": [250, 450, 350]})
print(books[books["price"] > 300])

# ==== Exercise 3 ====
# add a column "price_with_gst" (price times 1.18) and sort the table by it, biggest first
import pandas as pd

df = pd.DataFrame({
    "item":  ["pen", "bag", "book"],
    "price": [20, 800, 350],
})

df["price_with_gst"] = df["price"] * 1.18
print(df.sort_values("price_with_gst", ascending=False))
