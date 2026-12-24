# Step 2: Series
# Session 17: Pandas Introduction


# ==== Series ====
# A Series is a one-dimensional column. Each value has a label called the index.
# - The left column (0 1 2 3) is the index.
# - The right column is the values.
# - The last line shows the dtype (the data type), here int64.

# ---- Example ----
import pandas as pd

marks = pd.Series([85, 90, 78, 92])
print(marks)

# ==== Your own index ====
# - index= gives each value a name instead of a number.
# - name= names the Series (it becomes the column name in a table).
# - .index and .values give the two parts.

# ---- Example ----
import pandas as pd

marks = pd.Series([85, 90, 78, 92],
                  index=["Aman", "Ankit", "Neha", "Rohit"],
                  name="maths")
print(marks)
print(list(marks.index))
print(marks.values)
print(marks.name)

# ==== From a dictionary ====
# A dictionary becomes a Series: the keys are the index and the values are the data.

# ---- Example ----
import pandas as pd

stock = pd.Series({"apples": 30, "bananas": 12, "cherries": 45})
print(stock)
