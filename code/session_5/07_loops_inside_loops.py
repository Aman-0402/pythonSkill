# Step 7: Loops inside loops
# Session 5: Loops


# ==== Loops inside loops ====
# A loop can sit inside another loop. For every round of the outer loop, the inner loop
# runs completely.

# ---- A star triangle ----
for i in range(1, 5):
    print("*" * i)

# ==== A multiplication grid ====
# - The inner loop is indented one more level.
# - print() with nothing inside ends the line after each row.

# ---- Example ----
for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end=" ")
    print()
