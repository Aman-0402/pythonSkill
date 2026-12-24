# Step 7: lambda with sorted, min and max
# Session 11: Advanced Functions


# ==== lambda with sorted, min and max ====
# The key= argument takes a function that says what to compare. A lambda is perfect for
# it.

# ---- Example ----
words = ["banana", "kiwi", "apple", "fig"]
print(sorted(words))
print(sorted(words, key=len))
print(sorted(words, key=lambda w: w[-1]))
print(max(words, key=len))
print(min(words, key=lambda w: w[1]))
