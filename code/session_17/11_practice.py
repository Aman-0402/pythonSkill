# Practice: session 17, Pandas Introduction
# Solve each exercise live. Run the whole file, or one exercise at a time.

# ==== Exercise 1 ====
# make a Series of 4 city populations (any numbers) with the city names as the index, then print the biggest city
import pandas as pd

# ==== Exercise 2 ====
# make a DataFrame of 3 books with columns title, author and price, then print only the books costing more than 300
import pandas as pd

# ==== Exercise 3 ====
# add a column "price_with_gst" (price times 1.18) and sort the table by it, biggest first
import pandas as pd

df = pd.DataFrame({
    "item":  ["pen", "bag", "book"],
    "price": [20, 800, 350],
})
