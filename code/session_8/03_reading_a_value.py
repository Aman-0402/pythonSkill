# Step 3: Reading a value
# Session 8: Dictionaries


# ==== Reading a value ====
# Put the key in square brackets: d[key].

# ---- Example ----
student = {"name": "Aman", "age": 20, "city": "Delhi"}
print(student["name"])
print(student["age"] + 1)

# ==== get() is safer ====
# d.get(key) gives None instead of an error when the key is missing, and you can give a
# default value.

# ---- Example ----
student = {"name": "Aman", "age": 20}
print(student.get("name"))
print(student.get("city"))
print(student.get("city", "Unknown"))

# ==== Checking for a key ====
# Careful: in checks the keys, not the values. "Aman" in student is False.

# ---- Example ----
student = {"name": "Aman", "age": 20}
print("name" in student)
print("city" in student)
print("Aman" in student)
