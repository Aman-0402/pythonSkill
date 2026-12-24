# Step 6: The datetime module
# Session 12: Modules and Packages


# ==== The datetime module ====
# The datetime module works with dates and times. It has three main parts:

# ---- Example ----
from datetime import date, datetime

d = date(2026, 8, 15)
print(d)
print(d.year, d.month, d.day)

dt = datetime(2026, 8, 15, 9, 30)
print(dt)
print(dt.hour, dt.minute)

# ==== Today and now ====
# date.today() and datetime.now() read the computer clock, so the answer is different
# every time. This box only checks the type and the year.

# ---- Example ----
from datetime import date, datetime

today = date.today()
now = datetime.now()
print(type(today))
print(today.year >= 2025)
print(type(now))

# ==== Dates and timedelta ====
# Subtract two dates to get a timedelta. Add a timedelta to a date to move forward or
# back.

# ---- Example ----
from datetime import date, timedelta

start = date(2026, 1, 1)
end = date(2026, 3, 1)
gap = end - start
print(gap)
print(gap.days)

print(start + timedelta(days=30))
print(end - timedelta(weeks=1))
