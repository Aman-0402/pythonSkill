# Worked answers for the practice of session 18: Loading and Inspecting Data
# Show these after the class has tried.

# ==== Exercise 1 ====
# read this CSV text, then print its shape and the first 2 rows
import io
import pandas as pd

text = """product,price,stock
pen,5,100
book,350,20
bag,800,5
"""

df = pd.read_csv(io.StringIO(text))
print(df.shape)
print(df.head(2))

# ==== Exercise 2 ====
# read this semicolon text and print only the temp column
import io
import pandas as pd

text = """city;temp
Delhi;31
Mumbai;29
Pune;27
"""

df = pd.read_csv(io.StringIO(text), sep=";")
print(df["temp"])

# ==== Exercise 3 ====
# read this, print how many values are missing in each column, then describe the numbers
import io
import pandas as pd

text = """name,marks,attendance
Aman,85,90
Ankit,,80
Neha,78,
"""

df = pd.read_csv(io.StringIO(text))
print(df.isna().sum())
print(df.describe())
