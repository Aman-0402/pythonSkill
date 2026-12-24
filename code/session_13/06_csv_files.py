# Step 6: CSV files
# Session 13: File Handling


# ==== Writing a CSV ====
# - newline="" stops blank lines appearing between rows on Windows. Always use it with
#   csv.
# - writerow(list) writes one row. writerows(list of lists) writes many.

# ---- Example ----
import csv

rows = [
    ["name", "maths", "science"],
    ["Aman", 85, 90],
    ["Ankit", 70, 65],
    ["Neha", 92, 88],
]

with open("marks.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print(open("marks.csv").read())

# ==== Reading a CSV ====
# Each row is a list of strings. The numbers come back as text, such as "85". Convert
# them with int().

# ---- Example ----
import csv

with open("marks.csv", "w", newline="") as f:
    csv.writer(f).writerows([["name", "maths"], ["Aman", 85], ["Ankit", 70]])

with open("marks.csv", newline="") as f:
    for row in csv.reader(f):
        print(row)
