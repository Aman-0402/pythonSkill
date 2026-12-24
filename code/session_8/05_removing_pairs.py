# Step 5: Removing pairs
# Session 8: Dictionaries


# ==== Removing pairs ====

# ---- pop and del ----
d = {"a": 1, "b": 2, "c": 3, "d": 4}
print(d.pop("a"))
print(d.pop("z", "not found"))
del d["b"]
print(d)

# ---- popitem and clear ----
d = {"c": 3, "d": 4}
print(d.popitem())
print(d)
d.clear()
print(d)
