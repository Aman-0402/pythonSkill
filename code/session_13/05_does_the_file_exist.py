# Step 5: Does the file exist?
# Session 13: File Handling


# ==== Does the file exist? ====
# Opening a file that is not there for reading gives a FileNotFoundError.
# You can check first with the os module.
# Next class: There is a better way to handle a missing file than checking first: try
# and except. We learn it in the next session.

# ---- Example ----
import os

print(os.path.exists("missing.txt"))

with open("here.txt", "w") as f:
    f.write("hi")

print(os.path.exists("here.txt"))
print(os.path.getsize("here.txt"))

os.remove("here.txt")
print(os.path.exists("here.txt"))
