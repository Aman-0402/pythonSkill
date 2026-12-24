# Practice: session 13, File Handling
# Solve each exercise live. Run the whole file, or one exercise at a time.

# ==== Exercise 1 ====
# write the numbers 1 to 5, one per line, into nums.txt, then print the file
with open("nums.txt", "w") as f:
    pass

# ==== Exercise 2 ====
# read nums.txt and print the sum of the numbers
with open("nums.txt", "w") as f:
    f.write("1\n2\n3\n4\n5\n")

# ==== Exercise 3 ====
# append the line "6" to nums.txt, then print the number of lines
with open("nums.txt", "w") as f:
    f.write("1\n2\n3\n4\n5\n")
