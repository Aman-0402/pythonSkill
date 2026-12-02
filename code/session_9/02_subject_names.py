# Step 2: subject names
# The subjects never change, so we keep them in a TUPLE.

subjects = ("Maths", "Science", "English")

# Go through every subject
for subject in subjects:
    print(subject)

# ---- Subject with its marks ----
# The first subject matches the first mark, and so on.
# range(len(subjects)) gives the positions 0, 1, 2.
scores = [90, 80, 85]
for i in range(len(subjects)):
    print(subjects[i], scores[i])
