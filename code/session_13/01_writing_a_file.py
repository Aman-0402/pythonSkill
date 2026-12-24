# Step 1: Writing a file
# Session 13: File Handling


# ==== Writing a file ====
# - "w" makes the file if it is not there.
# - write() puts text in the file. It does not add a new line for you.
# - close() finishes the job. Always close a file you open.

# ---- Example ----
f = open("hello.txt", "w")
f.write("Hello, file!")
f.close()

f = open("hello.txt", "r")
print(f.read())
f.close()

# ==== New lines ====
# Put \n at the end of each line to start the next line.

# ---- Example ----
f = open("names.txt", "w")
f.write("Aman\n")
f.write("Ankit\n")
f.write("Neha\n")
f.close()

print(open("names.txt").read())
