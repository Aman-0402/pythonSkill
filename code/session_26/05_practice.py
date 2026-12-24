# Practice: session 26, Capstone, Part 1: Choose and Clean
# Solve each exercise live. Run the whole file, or one exercise at a time.

# ==== Exercise 1 ====
# write a function clean_names(df) that strips and title-cases the "name" column and drops duplicate rows, then try it
import pandas as pd

df = pd.DataFrame({"name": ["aman", "Aman ", "NEHA", "Neha"], "marks": [80, 80, 70, 70]})

# ==== Exercise 2 ====
# write a check() with assert for this table: marks between 0 and 100 and no blank names
import pandas as pd

df = pd.DataFrame({"name": ["Aman", "Neha", "Rohit"], "marks": [80, 70, 95]})

# ==== Exercise 3 ====
# add a column "passed" that is True when the marks are 50 or more, then print the table
import pandas as pd

df = pd.DataFrame({"name": ["Aman", "Neha", "Rohit", "Priya"], "marks": [45, 70, 95, 82]})
