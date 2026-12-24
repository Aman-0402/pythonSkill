# Worked answers for the practice of session 26: Capstone, Part 1: Choose and Clean
# Show these after the class has tried.

# ==== Exercise 1 ====
# write a function clean_names(df) that strips and title-cases the "name" column and drops duplicate rows, then try it
import pandas as pd

df = pd.DataFrame({"name": ["aman", "Aman ", "NEHA", "Neha"], "marks": [80, 80, 70, 70]})

def clean_names(df):
    df = df.copy()
    df["name"] = df["name"].str.strip().str.title()
    return df.drop_duplicates()
print(clean_names(df))

# ==== Exercise 2 ====
# write a check() with assert for this table: marks between 0 and 100 and no blank names
import pandas as pd

df = pd.DataFrame({"name": ["Aman", "Neha", "Rohit"], "marks": [80, 70, 95]})

def check(df):
    assert df["marks"].between(0, 100).all(), "marks out of range"
    assert df["name"].notna().all() and (df["name"].str.strip() != "").all(), "blank name"
    print("all checks passed")
check(df)

# ==== Exercise 3 ====
# add a column "passed" that is True when the marks are 50 or more, then print the table
import pandas as pd

df = pd.DataFrame({"name": ["Aman", "Neha", "Rohit", "Priya"], "marks": [45, 70, 95, 82]})

df["passed"] = df["marks"] >= 50
print(df)
