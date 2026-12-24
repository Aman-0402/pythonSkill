# Step 9: filter()
# Session 11: Advanced Functions


# ==== filter() ====
# filter(function, items) keeps only the items for which the function returns True.
# - The function must answer True or False for each item.
# - filter(None, items) removes every falsy item: 0, "", None, [].
# - Like map, it needs list() to show the result.

# ---- Example ----
nums = [1, 2, 3, 4, 5, 6, 7, 8]
print(list(filter(lambda n: n % 2 == 0, nums)))
print(list(filter(lambda n: n > 5, nums)))

words = ["apple", "", "kiwi", "", "fig"]
print(list(filter(None, words)))
print(list(filter(lambda w: len(w) > 3, words)))

# ==== Passing marks ====

# ---- Example ----
marks = {"Aman": 85, "Ankit": 42, "Kabir": 67, "Meera": 30}
passed = list(filter(lambda name: marks[name] >= 50, marks))
print(passed)
