# Common mistakes: session 25, Exploratory Data Analysis (EDA)

# ==== Common mistakes ====
# Try it: one typing mistake changes the average a lot
# This fails on purpose. Remove the # signs to see the error.
# import pandas as pd
#
# qty = pd.Series([2, 3, 1, 4, 2, 500])
# print("mean with the mistake:", round(qty.mean(), 1))
# print("median with the mistake:", qty.median())
# print("mean without it:", qty[qty < 100].mean())
