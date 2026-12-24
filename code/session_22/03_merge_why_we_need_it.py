# Step 3: merge: why we need it
# Session 22: Sorting, Merging and Joining


# ==== merge: why we need it ====
# Real data is split over several tables. Students are in one, their marks in another,
# linked by an id. To get names next to marks we merge (join) them, just like a SQL JOIN
# or an Excel VLOOKUP.
# - on="id" is the key: the column that appears in both tables.
# - The result has the columns of both, and a row only when the id is in both tables.
# - Rohit (id 4) has no marks, and id 5 has no student, so both are left out. That is an
#   inner join, the default.

# ---- Example ----
import pandas as pd

students = pd.DataFrame({
    "id":   [1, 2, 3, 4],
    "name": ["Aman", "Ankit", "Neha", "Rohit"],
    "city": ["Delhi", "Mumbai", "Delhi", "Pune"],
})
marks = pd.DataFrame({
    "id":    [1, 2, 3, 5],
    "maths": [85, 90, 78, 60],
})

print(students)
print()
print(marks)
print()
print(pd.merge(students, marks, on="id"))
