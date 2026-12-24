# Step 1: What is a dictionary?
# Session 8: Dictionaries


# ==== What is a dictionary? ====
# A dictionary stores key-value pairs inside curly brackets { }. You find a value by its
# key, not by a position, like looking up a word in a real dictionary.
# - Pairs: each item is key: value, separated by commas.
# - Keys are unique: a repeated key keeps only the last value.
# - Keys must be immutable: strings, numbers and tuples work, lists do not.
# - Values can be anything: numbers, text, lists, even other dictionaries.
# - Ordered: a dictionary remembers the order the items were added.
# - Mutable: you can add, change and remove pairs.
# Ask: In a list you find an item by its position. How do you find it in a dictionary?

# ---- dictionaries.py ----
student = {"name": "Aman", "age": 20, "city": "Delhi"}
print(student)
print(len(student))
print(type(student))
