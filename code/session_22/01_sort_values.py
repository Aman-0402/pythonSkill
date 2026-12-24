# Step 1: sort_values
# Session 22: Sorting, Merging and Joining


# ==== sort_values ====
# - sort_values("maths") sorts from the smallest (ascending is the default).
# - ascending=False puts the biggest first.
# - A list of columns sorts by the first, and uses the next to break ties.
# - ascending=[True, False] gives each column its own direction: city A to Z, then maths
#   high to low.
# - The row labels travel with their rows, so they look shuffled. Add
#   .reset_index(drop=True) for a fresh 0, 1, 2 ...

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Neha", "Rohit", "Priya"],
    "city":  ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai"],
    "maths": [85, 90, 78, 92, 66],
})

print(df.sort_values("maths"))
print()
print(df.sort_values("maths", ascending=False))
print()
print(df.sort_values(["city", "maths"], ascending=[True, False]))
