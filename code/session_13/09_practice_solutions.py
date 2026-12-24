# Worked answers for the practice of session 13: File Handling
# Show these after the class has tried.

# ==== Exercise 1 ====
# write the numbers 1 to 5, one per line, into nums.txt, then print the file
with open("nums.txt", "w") as f:
    pass

with open("nums.txt", "w") as f:
    for i in range(1, 6):
        f.write(str(i) + "\n")
print(open("nums.txt").read())

# ==== Exercise 2 ====
# read nums.txt and print the sum of the numbers
with open("nums.txt", "w") as f:
    f.write("1\n2\n3\n4\n5\n")


with open("nums.txt") as f:
    print(sum(int(line) for line in f))

# ==== Exercise 3 ====
# append the line "6" to nums.txt, then print the number of lines
with open("nums.txt", "w") as f:
    f.write("1\n2\n3\n4\n5\n")


with open("nums.txt", "a") as f:
    f.write("6\n")
print(len(open("nums.txt").readlines()))
