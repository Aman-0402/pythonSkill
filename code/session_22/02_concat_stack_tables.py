# Step 2: concat: stack tables
# Session 22: Sorting, Merging and Joining


# ==== concat: stack tables ====
# pd.concat glues tables together. Use it when you have the same kind of data in pieces:
# one file per month, one per branch.
# - pd.concat([a, b]) stacks the rows of b under a (the tables are given in a list).
# - The old row numbers are kept, so you see 0, 1, 0, 1. ignore_index=True renumbers
#   them.
# - keys=["Jan", "Feb"] remembers which piece each row came from, as an extra index
#   level.

# ---- Example ----
import pandas as pd

jan = pd.DataFrame({"item": ["pen", "book"], "qty": [10, 2]})
feb = pd.DataFrame({"item": ["pen", "bag"], "qty": [15, 1]})

print(pd.concat([jan, feb]))
print()
print(pd.concat([jan, feb], ignore_index=True))
print()
both = pd.concat([jan, feb], keys=["Jan", "Feb"])
print(both)
print()
print(both.loc["Feb"])
