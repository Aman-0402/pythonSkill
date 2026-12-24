# Step 8: Saving your work
# Session 18: Loading and Inspecting Data


# ==== Saving your work ====
# - to_csv("file.csv") saves the table. Add index=False so the 0, 1, 2 row numbers are
#   not written as an extra column.
# - Without a file name, to_csv() just returns the CSV text. That is a nice way to see
#   exactly what would be saved.
# - to_excel("file.xlsx", index=False) does the same for Excel.
# The index=False habit: Forget index=False and the next read_csv brings back an extra
# column called Unnamed: 0. If you ever see that name, this is why.

# ---- Example ----
import io
import pandas as pd

df = pd.DataFrame({"name": ["Aman", "Ankit"], "maths": [85, 90]})

print(df.to_csv(index=False))      # no file name: returns the text
df.to_csv("students_out.csv", index=False)   # on your computer: saves a file
