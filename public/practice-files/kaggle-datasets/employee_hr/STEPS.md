# employee_hr

Company staff records (600 rows, blank salaries and ratings).

**Story:** HR wants to understand pay and why people leave.

> This is a practice dataset made up for this course, in the style of the data sets on Kaggle. The numbers are not real. Real files from kaggle.com work exactly the same way.

## What is in the file

- `emp_id`: employee number
- `department, job_level, city`: where and at what level they work
- `gender, age`: about the person
- `years_at_company`: years since joining
- `salary`: yearly salary in rupees
- `performance_rating`: 1 (poor) to 5 (excellent)
- `left_company`: Yes if the person left

## Work step by step

Open a new notebook in the same folder as `employee_hr.csv`. Do one step after each session, and write one sentence under every result.

1. **Session 18.** Load it and look: shape, info, describe. How many people left the company?
2. **Session 19.** Filter: IT staff with salary above 1 million; Managers with a rating of 4 or more.
3. **Session 20.** Clean: fill blank salaries with the median of the job_level, fill blank ratings with 3.
4. **Session 21.** Group: average salary by department and job_level (pivot_table). Percentage who left by department.
5. **Session 23.** Chart: a bar chart of average salary by department, and a histogram of age.
6. **Session 24.** Seaborn: box plot of salary by job_level; scatter of years_at_company against salary.
7. **Session 25.** EDA: which factors go with leaving? Write 5 findings.

## Finish

Write a short report: the question, three findings with a chart each, the limits, and what you would do next (session 28).
