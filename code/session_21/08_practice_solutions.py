# Worked answers for the practice of session 21: Grouping and Aggregation
# Show these after the class has tried.

# ==== Exercise 1 ====
# print the total salary of each department
import pandas as pd

df = pd.DataFrame({
    "dept":   ["HR", "IT", "IT", "HR", "Sales", "IT"],
    "salary": [30, 60, 70, 35, 40, 65],
})

print(df.groupby("dept")["salary"].sum())

# ==== Exercise 2 ====
# for each department print the number of people, the average salary and the highest salary (use named aggregation)
import pandas as pd

df = pd.DataFrame({
    "dept":   ["HR", "IT", "IT", "HR", "Sales", "IT"],
    "salary": [30, 60, 70, 35, 40, 65],
})

print(df.groupby("dept").agg(people=("salary", "count"), average=("salary", "mean"), highest=("salary", "max")))

# ==== Exercise 3 ====
# count how many students there are in each city, as percentages
import pandas as pd

df = pd.DataFrame({"city": ["Delhi", "Pune", "Delhi", "Mumbai", "Delhi", "Pune"]})

print(df["city"].value_counts(normalize=True) * 100)

# ==== Exercise 4 ====
# make a pivot table of average marks with city down the side and gender across the top
import pandas as pd

df = pd.DataFrame({
    "city":   ["Delhi", "Pune", "Delhi", "Pune"],
    "gender": ["M", "F", "F", "M"],
    "marks":  [80, 70, 90, 60],
})

print(df.pivot_table(index="city", columns="gender", values="marks", aggfunc="mean"))
