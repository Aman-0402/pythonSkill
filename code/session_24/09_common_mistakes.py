# Common mistakes: session 24, Seaborn

# ==== Common mistakes ====
# Try it: this fails on purpose (a column name that does not exist)
# This fails on purpose. Remove the # signs to see the error.
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
#
# df = pd.DataFrame({"city": ["A", "B", "A"], "marks": [60, 70, 80]})
# sns.boxplot(data=df, x="city", y="Marks")
# plt.show()

# ==== Common mistakes ====
# Try it: this also fails on purpose (corr on text)
# This fails on purpose. Remove the # signs to see the error.
# import pandas as pd
#
# df = pd.DataFrame({"city": ["A", "B", "A"], "marks": [60, 70, 80]})
# print(df.corr())
