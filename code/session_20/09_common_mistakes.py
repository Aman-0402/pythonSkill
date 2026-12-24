# Common mistakes: session 20, Data Cleaning

# ==== Common mistakes ====
# Try it: this fails on purpose (NaN cannot become an int)
# This fails on purpose. Remove the # signs to see the error.
# import numpy as np
# import pandas as pd
#
# s = pd.Series([1, 2, np.nan])
# print(s.astype(int))

# ==== Common mistakes ====
# Try it: this also fails on purpose (.str on numbers)
# This fails on purpose. Remove the # signs to see the error.
# import pandas as pd
#
# s = pd.Series([10, 20, 30])
# print(s.str.upper())
