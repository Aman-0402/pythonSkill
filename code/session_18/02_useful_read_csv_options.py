# Step 2: Useful read_csv options
# Session 18: Loading and Inspecting Data


# ==== sep: a different separator ====
# Files from some countries use semicolons, and some use tabs. Tell pandas with sep=.
# Without sep=";" everything ended up squashed into one column. If a table looks like
# one wide column, the separator is wrong.

# ---- Example ----
import io
import pandas as pd

text = """name;maths
Aman;85
Ankit;90
"""

print(pd.read_csv(io.StringIO(text)))
print()
print(pd.read_csv(io.StringIO(text), sep=";"))

# ==== usecols and nrows: read less ====
# For a file with millions of rows, nrows= lets you peek at the top quickly, and
# usecols= saves memory by loading only what you need.

# ---- Example ----
import io
import pandas as pd

text = """name,city,age,maths
Aman,Delhi,20,85
Ankit,Mumbai,22,90
Neha,Delhi,21,78
Rohit,Pune,23,92
"""

print(pd.read_csv(io.StringIO(text), usecols=["name", "maths"]))
print()
print(pd.read_csv(io.StringIO(text), nrows=2))
