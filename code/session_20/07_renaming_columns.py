# Step 7: Renaming columns
# Session 20: Data Cleaning


# ==== Renaming columns ====
# - rename(columns={"old": "new"}) changes chosen columns only.
# - df.columns.str.strip().str.lower().str.replace(" ", "_") cleans every name at once:
#   no stray spaces, all lower case, _ instead of spaces.
# - Names like maths_marks can be used as df.maths_marks and are easier to type.
# A tidy-names habit: Right after loading a file, run df.columns =
# df.columns.str.strip().str.lower().str.replace(" ", "_"). It prevents many KeyErrors
# caused by invisible spaces.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "Student Name": ["Aman", "Ankit"],
    " City ":        ["Delhi", "Mumbai"],
    "Maths Marks":   [85, 90],
})

print(list(df.columns))

df = df.rename(columns={"Student Name": "name", " City ": "city"})
print(list(df.columns))

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print(list(df.columns))
