# Step 9: Lists and functions
# Session 10: Functions


# ==== Lists and functions ====
# A function gets the same list, not a copy. Changing it inside changes it outside too
# (lists are mutable). Numbers and strings cannot be changed this way.

# ---- Example ----
def add_item(items):
    items.append("new")

def add_ten(n):
    n = n + 10

stuff = ["a", "b"]
add_item(stuff)
print(stuff)

x = 5
add_ten(x)
print(x)
