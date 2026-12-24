# Step 1: Next: SQL
# Session 29: Final Assessment and Next Steps


# ==== Next: SQL ====
# SQL is the language for asking questions of a database. If you know pandas, you
# already know the ideas: only the words change.
# Python includes a small database called SQLite. Here is real SQL running on a pandas
# table:
# The two results are the same. SQL reads almost like English, and it works on tables of
# millions of rows that are too big for a CSV. Start with SQLite or a free online
# practice site, then try MySQL or PostgreSQL.

# ---- Example ----
import sqlite3
import pandas as pd

students = pd.DataFrame({
    "name":  ["Aman", "Ankit", "Neha", "Rohit", "Priya", "Sana"],
    "city":  ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Pune"],
    "maths": [85, 90, 78, 92, 66, 74],
})

conn = sqlite3.connect(":memory:")
students.to_sql("students", conn, index=False)

query = """
SELECT city, COUNT(*) AS students, ROUND(AVG(maths), 1) AS avg_maths
FROM students
WHERE maths >= 70
GROUP BY city
ORDER BY avg_maths DESC
"""
print(pd.read_sql(query, conn))

print()
print(students[students["maths"] >= 70].groupby("city")["maths"].agg(["count", "mean"]).round(1))
