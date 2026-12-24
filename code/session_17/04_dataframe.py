# Step 4: DataFrame
# Session 17: Pandas Introduction


# ==== DataFrame ====
# A DataFrame is a table: rows and columns, each column its own Series. The easiest way
# to make one is from a dictionary: each key is a column name, each value is a list for
# that column.
# - The bold column on the left (0 1 2 3) is the row index.
# - The top row has the column names.
# - All the lists must be the same length.

# ---- Example ----
import pandas as pd

data = {
    "name":    ["Aman", "Ankit", "Neha", "Rohit"],
    "maths":   [85, 70, 92, 55],
    "science": [90, 65, 88, 60],
}

df = pd.DataFrame(data)
print(df)

# ==== The parts of a DataFrame ====
# A column of text shows the dtype object. (Some newer versions of pandas call it str.)

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha", "Rohit"],
    "maths":   [85, 70, 92, 55],
    "science": [90, 65, 88, 60],
})

print(df.shape)
print(list(df.columns))
print(list(df.index))
print(df.size)

# ---- Example ----
import pandas as pd

df = pd.DataFrame({"maths": [85, 70, 92], "ratio": [0.5, 0.25, 0.75]})

print(df.dtypes)
print(df.values)
