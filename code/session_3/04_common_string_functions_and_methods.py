# Step 4: Common string functions and methods
# Session 3: Strings and Operators


# ==== Common string functions and methods ====
# len() is a function. The rest are methods, called with a dot.

# ---- Example ----
s = "  Hello Python  "
print(len(s))

# ==== upper() and lower() ====

# ---- upper(): make every letter a capital ----
text = "hello python"
print(text.upper())

# ---- lower(): make every letter small ----
text = "HELLO Python"
print(text.lower())

# ==== title() and capitalize() ====

# ---- title(): capital letter at the start of every word ----
text = "learning python is fun"
print(text.title())

# ---- capitalize(): capital only at the start of the string ----
text = "learning python is fun"
print(text.capitalize())

# ==== strip(), lstrip() and rstrip() ====
# The [ and ] in these examples make the spaces easy to see.

# ---- strip(): remove spaces from both ends ----
text = "   hi there   "
print("[" + text + "]")
print("[" + text.strip() + "]")

# ---- lstrip() and rstrip(): remove spaces from one end only ----
text = "   hi there   "
print("[" + text.lstrip() + "]")
print("[" + text.rstrip() + "]")

# ==== replace() ====

# ---- replace(a, b): change every a into b ----
text = "I like cats. Cats are cute."
print(text.replace("cats", "dogs"))
print(text.replace("c", "k"))

# ---- replace(a, b, n): change only the first n ----
text = "a-b-c-d"
print(text.replace("-", " "))
print(text.replace("-", " ", 2))

# ==== find() and count() ====

# ---- find(x): index of the first match, or -1 ----
word = "banana"
print(word.find("n"))
print(word.find("an"))
print(word.find("z"))

# ---- count(x): how many times x appears ----
word = "banana"
print(word.count("a"))
print(word.count("an"))
print(word.count("z"))

# ==== startswith() and endswith() ====

# ---- startswith(x): does the text begin with x? ----
name = "python.py"
print(name.startswith("py"))
print(name.startswith("java"))

# ---- endswith(x): does the text end with x? ----
name = "python.py"
print(name.endswith(".py"))
print(name.endswith(".txt"))

# ==== isdigit() and isalpha() ====

# ---- isdigit(): are all characters digits? ----
print("123".isdigit())
print("12a".isdigit())
print("".isdigit())

# ---- isalpha(): are all characters letters? ----
print("abc".isalpha())
print("ab1".isalpha())
print("hello world".isalpha())

# ==== split() ====

# ---- split(): break the text into a list of words ----
text = "red green blue"
print(text.split())
print(len(text.split()))

# ---- split(x): break at every x ----
data = "Aman,22,Delhi"
print(data.split(","))
name = data.split(",")[0]
print(name)

# ==== join() ====

# ---- join(): glue the items of a list together ----
words = ["red", "green", "blue"]
print("-".join(words))
print(" ".join(words))
print("".join(words))

# ---- split() and join() together ----
sentence = "python is easy"
words = sentence.split()
print("_".join(words))

# ==== Try the methods ====

# ---- Example ----
text = "python is easy"
print(text.upper())
print(text.title())
print(text.replace("easy", "powerful"))
print(text.split())
print(text.count("s"))

# ==== Methods return a new string ====
# Important: Methods return a new string. They do not change the original.

# ---- Example ----
name = "aman"
name.upper()
print(name)
name = name.upper()
print(name)
