# Step 2: Ways to import
# Session 12: Modules and Packages


# ==== Ways to import ====
# Avoid import *: from math import * pours every name into your program. You cannot tell
# where a name came from, and it can hide your own names. Import only what you need.
# Put all your import lines at the top of the file.

# ---- Example ----
import math
print(math.sqrt(16))

from math import sqrt, pi
print(sqrt(25))
print(pi)

import math as m
print(m.floor(3.9))
