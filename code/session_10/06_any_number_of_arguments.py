# Step 6: Any number of arguments
# Session 10: Functions


# ==== Any number of arguments ====
# A parameter with a star collects all the extra arguments into a tuple.
# Note: print() itself works this way: it takes any number of values.

# ---- Example ----
def total(*nums):
    print(nums)
    return sum(nums)

print(total(1, 2, 3))
print(total(10, 20))
print(total())
