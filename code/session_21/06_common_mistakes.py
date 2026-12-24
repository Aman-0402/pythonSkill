# Common mistakes: session 21, Grouping and Aggregation

# ==== Common mistakes ====
# Try it: nothing useful is printed (no calculation after groupby)
# This fails on purpose. Remove the # signs to see the error.
# import pandas as pd
#
# df = pd.DataFrame({"city": ["Delhi", "Pune"], "maths": [85, 90]})
# print(df.groupby("city"))

# ==== Common mistakes ====
# Try it: this fails on purpose (wrong column name)
# This fails on purpose. Remove the # signs to see the error.
# import pandas as pd
#
# df = pd.DataFrame({"city": ["Delhi", "Pune"], "maths": [85, 90]})
# print(df.groupby("city")["Maths"].mean())
