# Practice: session 18, Loading and Inspecting Data
# Solve each exercise live. Run the whole file, or one exercise at a time.

# ==== Exercise 1 ====
# read this CSV text, then print its shape and the first 2 rows
import io
import pandas as pd

text = """product,price,stock
pen,5,100
book,350,20
bag,800,5
"""

# ==== Exercise 2 ====
# read this semicolon text and print only the temp column
import io
import pandas as pd

text = """city;temp
Delhi;31
Mumbai;29
Pune;27
"""

# ==== Exercise 3 ====
# read this, print how many values are missing in each column, then describe the numbers
import io
import pandas as pd

text = """name,marks,attendance
Aman,85,90
Ankit,,80
Neha,78,
"""
