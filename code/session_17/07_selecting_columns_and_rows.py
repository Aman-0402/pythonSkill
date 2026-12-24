# Step 7: Selecting columns and rows
# Session 17: Pandas Introduction


# ==== Columns ====
# - df["maths"] (one name) gives a Series.
# - df[["name", "maths"]] (a list of names, so double brackets) gives a DataFrame.
# - df.maths also works, but only when the name has no spaces. Prefer df["maths"].

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha"],
    "maths":   [85, 70, 92],
    "science": [90, 65, 88],
})

print(df["maths"])
print(type(df["maths"]).__name__)
print(df[["name", "maths"]])
print(type(df[["name", "maths"]]).__name__)

# ==== Filtering rows ====
# The same rules as NumPy: use & and |, with each condition in brackets.

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Neha", "Rohit"],
    "maths": [85, 70, 92, 55],
})

print(df[df["maths"] >= 80])
print(df[(df["maths"] > 60) & (df["maths"] < 90)])
