# Practice: session 20, Data Cleaning
# Solve each exercise live. Run the whole file, or one exercise at a time.

# ==== Exercise 1 ====
# fill the missing prices with the average price, then print the table
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "item":  ["pen", "book", "bag", "ruler"],
    "price": [5, np.nan, 800, np.nan],
})

# ==== Exercise 2 ====
# clean the names (strip, title case) and then remove the duplicate rows
import pandas as pd

df = pd.DataFrame({"name": ["aman", "Aman ", " ANKIT", "Ankit", "Neha"]})

# ==== Exercise 3 ====
# turn the "fee" column into numbers (remove the commas) and print the total
import pandas as pd

df = pd.DataFrame({"fee": ["1,000", "1,500", "1,200"]})

# ==== Exercise 4 ====
# tidy these column names (lower case, no spaces, underscores) and print them
import pandas as pd

df = pd.DataFrame({"First Name": ["Aman"], " Total Marks ": [85], "CITY": ["Delhi"]})
