# Common mistakes: session 19, Selecting and Filtering

# ==== Common mistakes ====
# Try it: this fails on purpose (and instead of &)
# This fails on purpose. Remove the # signs to see the error.
# import pandas as pd
#
# df = pd.DataFrame({"maths": [85, 90, 40], "science": [70, 88, 30]})
# print(df[(df["maths"] > 50) and (df["science"] > 50)])

# ==== Common mistakes ====
# Try it: this also fails on purpose (wrong column name)
# This fails on purpose. Remove the # signs to see the error.
# import pandas as pd
#
# df = pd.DataFrame({"maths": [85, 90, 40]})
# print(df["Maths"])
