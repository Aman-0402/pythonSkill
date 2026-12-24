# Step 5: Examples with random
# Session 12: Modules and Packages


# ==== Roll two dice ====

# ---- Example ----
import random

d1 = random.randint(1, 6)
d2 = random.randint(1, 6)
print("You rolled", d1, "and", d2)
print("Total:", d1 + d2)
