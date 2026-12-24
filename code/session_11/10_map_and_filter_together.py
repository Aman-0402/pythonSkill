# Step 10: map and filter together
# Session 11: Advanced Functions


# ==== map and filter together ====
# Chain them: filter first, then map.

# ---- Example ----
nums = [1, 2, 3, 4, 5, 6]
even_squares = list(map(lambda n: n * n, filter(lambda n: n % 2 == 0, nums)))
print(even_squares)
