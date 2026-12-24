# Step 2: Keyword arguments
# Session 11: Advanced Functions


# ==== Keyword arguments ====
# Name the argument in the call: name=value. The order no longer matters, and the code
# is easier to read.
# - Positional arguments come first, keyword arguments after them.
# - You cannot give the same parameter twice.
# - Built-in functions use this: print(..., sep="-", end="!") and sorted(...,
#   reverse=True).

# ---- Example ----
def book(title, author, year=2020):
    return f"{title} by {author} ({year})"

print(book("Python Basics", "Aman"))
print(book(author="Ankit", title="Data Tricks"))
print(book("Loops", "Kabir", year=2018))
