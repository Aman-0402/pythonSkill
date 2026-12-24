# Step 9: Sets in real life
# Session 7: Tuples and Sets


# ==== Sets in real life ====
# Two classes. Who is in both? sorted() puts the names in order.

# ---- Example ----
maths = {"Aman", "Ankit", "Kabir"}
science = {"Ankit", "Kabir", "Meera"}
print(sorted(maths & science))

# ==== Unique letters ====

# ---- Example ----
word = "mississippi"
print(len(word))
print(len(set(word)))
