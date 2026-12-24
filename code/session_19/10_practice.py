# Practice: session 19, Selecting and Filtering
# Solve each exercise live. Run the whole file, or one exercise at a time.

# ==== Exercise 1 ====
# print only the name and city of students older than 21
import pandas as pd

df = pd.DataFrame({
    "name": ["Aman", "Ankit", "Neha", "Rohit"],
    "city": ["Delhi", "Mumbai", "Delhi", "Pune"],
    "age":  [20, 22, 21, 23],
})

# ==== Exercise 2 ====
# print the students from Delhi whose maths is above 80
import pandas as pd

df = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Neha", "Rohit"],
    "city":  ["Delhi", "Mumbai", "Delhi", "Pune"],
    "maths": [85, 90, 78, 92],
})

# ==== Exercise 3 ====
# add a column "total" (maths + science) and a column "result" ("Pass" if total is at least 150, else "Fail")
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha"],
    "maths":   [85, 90, 60],
    "science": [78, 88, 55],
})

# ==== Exercise 4 ====
# using iloc, print the last 2 rows and only the first 2 columns
import pandas as pd

df = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Neha", "Rohit"],
    "city":  ["Delhi", "Mumbai", "Delhi", "Pune"],
    "maths": [85, 90, 78, 92],
})
