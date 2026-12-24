# Step 1: What is pandas?
# Session 17: Pandas Introduction


# ==== What is pandas? ====
# pandas is the main Python package for tables of data, like an Excel sheet inside
# Python. It sits on top of NumPy and adds labels: names for rows and columns.
# - Read data from CSV, Excel and more.
# - Clean it, filter it, sort it and summarise it.
# - Used everywhere in data analysis and machine learning.
# By convention we import it as pd. pandas has two main building blocks:
# pandas in the Try it boxes: The first box that imports pandas downloads it (a few
# seconds, more than NumPy). After that it is quick. Some printed details, like the word
# object for text columns, can be different in newer versions of pandas on your own
# computer.

# ---- Example ----
import pandas as pd

print(pd.__name__)
print(type(pd.Series([1, 2, 3])).__name__)
print(type(pd.DataFrame({"a": [1, 2]})).__name__)
