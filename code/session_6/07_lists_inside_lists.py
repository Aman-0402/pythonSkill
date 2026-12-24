# Step 7: Lists inside lists
# Session 6: Lists


# ==== Lists inside lists ====
# A list can hold other lists. This is how you store a table of rows and columns.

# ---- Example ----
matrix = [[1, 2, 3], [4, 5, 6]]
print(matrix)

# ==== One row ====
# matrix[1] is the second row.

# ---- Example ----
matrix = [[1, 2, 3], [4, 5, 6]]
print(matrix[1])

# ==== One item ====
# matrix[1][2] is the third item of the second row: first the row, then the item.

# ---- Example ----
matrix = [[1, 2, 3], [4, 5, 6]]
print(matrix[1][2])
