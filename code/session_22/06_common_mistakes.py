# Common mistakes: session 22, Sorting, Merging and Joining

# ==== Common mistakes ====
# Try it: this fails on purpose (number key against text key)
# This fails on purpose. Remove the # signs to see the error.
# import pandas as pd
#
# a = pd.DataFrame({"id": [1, 2], "name": ["Aman", "Ankit"]})
# b = pd.DataFrame({"id": ["1", "2"], "maths": [85, 90]})
#
# print(pd.merge(a, b, on="id"))
