# Worked answers for the practice of session 29: Final Assessment and Next Steps
# Show these after the class has tried.

# ==== Exercise 1 ====
# print the shape, the missing values per column, the number of duplicate rows, and the describe() of the numbers
import io
import pandas as pd

text = """student,class,maths,science,english,attendance
Aman,10A,85,78,72,92
Ankit,10B,90,88,81,85
Neha,10A,78,,69,90
Rohit,10B,92,95,88,95
Priya,10A,66,70,,70
Ankit,10B,90,88,81,85
Sana,10B,,81,75,88
Kabir,10A,81,79,70,260
"""
df = pd.read_csv(io.StringIO(text))

print(df.shape)
print(df.isna().sum())
print(df.duplicated().sum())
print(df.describe())

# ==== Exercise 2 ====
# drop the duplicate row, fix the impossible attendance (above 100) by setting it to blank, fill blank marks with the column median, then print info()
import io
import numpy as np
import pandas as pd

text = """student,class,maths,science,english,attendance
Aman,10A,85,78,72,92
Ankit,10B,90,88,81,85
Neha,10A,78,,69,90
Rohit,10B,92,95,88,95
Priya,10A,66,70,,70
Ankit,10B,90,88,81,85
Sana,10B,,81,75,88
Kabir,10A,81,79,70,260
"""
df = pd.read_csv(io.StringIO(text))

df = df.drop_duplicates()
df.loc[df["attendance"] > 100, "attendance"] = np.nan
for col in ["maths", "science", "english"]:
    df[col] = df[col].fillna(df[col].median())
df.info()

# ==== Exercise 3 ====
# add a column "total" and a column "grade" (A: 85 or more on average, B: 70 to 84, C: below 70), then print the average total per class and the student with the highest total
import io
import numpy as np
import pandas as pd

text = """student,class,maths,science,english
Aman,10A,85,78,72
Ankit,10B,90,88,81
Neha,10A,78,70,69
Rohit,10B,92,95,88
Priya,10A,66,70,60
Sana,10B,74,81,75
"""
df = pd.read_csv(io.StringIO(text))

df["total"] = df[["maths", "science", "english"]].sum(axis=1)
avg = df["total"] / 3
df["grade"] = np.where(avg >= 85, "A", np.where(avg >= 70, "B", "C"))
print(df.groupby("class")["total"].mean())
print(df.loc[df["total"].idxmax(), "student"])

# ==== Exercise 4 ====
# draw a bar chart of the average marks of each subject, with a title that states the finding and labelled axes, then print one sentence that names the strongest and weakest subject
import io
import pandas as pd
import matplotlib.pyplot as plt

text = """student,maths,science,english
Aman,85,78,72
Ankit,90,88,81
Neha,78,70,69
Rohit,92,95,88
Priya,66,70,60
Sana,74,81,75
"""
df = pd.read_csv(io.StringIO(text))

means = df[["maths", "science", "english"]].mean()
means.plot(kind="bar")
plt.title("Maths is the strongest subject")
plt.xlabel("Subject")
plt.ylabel("Average marks")
plt.show()
print(f"Strongest: {means.idxmax()}, weakest: {means.idxmin()}")
