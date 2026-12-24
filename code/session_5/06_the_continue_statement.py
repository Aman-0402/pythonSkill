# Step 6: The continue statement
# Session 5: Loops


# ==== The continue statement ====
# continue skips the rest of the current round and goes straight to the next one. The
# loop does not stop.

# ---- Skip the even numbers ----
for i in range(1, 8):
    if i % 2 == 0:
        continue
    print(i)

# ==== break and continue together ====

# ---- Example ----
for i in range(1, 10):
    if i == 3:
        continue
    if i == 6:
        break
    print(i)
