# Step 7: Formatting dates
# Session 12: Modules and Packages


# ==== Formatting dates ====
# strftime turns a date into text in the shape you want.

# ---- Example ----
from datetime import datetime

dt = datetime(2026, 8, 5, 9, 30)
print(dt.strftime("%d/%m/%Y"))
print(dt.strftime("%d %B %Y"))
print(dt.strftime("%A, %H:%M"))
