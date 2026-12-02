# Step 3: many students
# A DICTIONARY keeps each name together with its list of marks.

marks = {"Aman": [90, 80, 85], "Riya": [70, 95, 88], "Kabir": [35, 30, 42]}
print(marks["Aman"])    # the marks of one student

# ---- Add a new student ----
# Start with an empty dictionary and add one key at a time.
students = {}
students["Aman"] = [90, 80, 85]
students["Riya"] = [70, 95, 88]
print(students)
print(len(students))    # how many students are saved

# ---- Do not add twice ----
# "in" checks if the name (key) is already saved.
name = "Aman"
if name in students:
    print(name, "is already saved")
else:
    students[name] = [60, 60, 60]

# ---- Clean the name ----
# strip() removes the spaces around the name.
# title() fixes the capital letters: aMAN -> Aman
name = "  aMAN "
name = name.strip().title()
print(name)
