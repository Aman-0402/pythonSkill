# Worked answers for the practice of session 28: Presentation and Reporting
# Show these after the class has tried.

# ==== Exercise 1 ====
# write this table to CSV text without the row numbers and print it
import pandas as pd

df = pd.DataFrame({"city": ["Delhi", "Pune"], "revenue": [238849, 100518]})

print(df.to_csv(index=False))

# ==== Exercise 2 ====
# write the two tables to one Excel file (two sheets), read the sheet names back and print them
import io
import openpyxl
import pandas as pd

sales = pd.DataFrame({"month": ["Jan", "Feb"], "revenue": [100, 120]})
costs = pd.DataFrame({"month": ["Jan", "Feb"], "cost": [70, 80]})
file = io.BytesIO()

with pd.ExcelWriter(file) as writer:
    sales.to_excel(writer, sheet_name="Sales", index=False)
    costs.to_excel(writer, sheet_name="Costs", index=False)
print(pd.ExcelFile(file).sheet_names)

# ==== Exercise 3 ====
# print one sentence with an f-string that says the number of rows and the total revenue
import pandas as pd

df = pd.DataFrame({"city": ["Delhi", "Pune", "Delhi", "Mumbai"], "revenue": [50000, 30000, 25000, 40000]})

print(f"{len(df)} rows, total revenue {df['revenue'].sum()}")
