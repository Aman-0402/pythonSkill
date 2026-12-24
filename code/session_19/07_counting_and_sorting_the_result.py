# Step 7: Counting and sorting the result
# Session 19: Selecting and Filtering


# ==== Counting and sorting the result ====
# - len(top) counts the matching rows.
# - (condition).sum() also counts them: each True is 1.
# - (condition).mean() is the fraction that match (0.5 means half).
# - nlargest(2, "maths") gives the top 2 rows (nsmallest the bottom).
# - Row labels keep their old numbers after filtering. Add .reset_index(drop=True) for a
#   fresh 0, 1, 2 ...

# ---- Example ----
import pandas as pd

df = pd.DataFrame({
    "name":    ["Aman", "Ankit", "Neha", "Rohit", "Priya", "Sana"],
    "maths":   [85, 90, 78, 92, 66, 74],
})

top = df[df["maths"] > 80]
print(len(top))
print((df["maths"] > 80).sum())
print((df["maths"] > 80).mean())
print()
print(top.sort_values("maths", ascending=False))
print()
print(df.nlargest(2, "maths"))
