# students_performance

Student exam scores (1006 rows, with blanks and 6 repeated rows).

**Story:** A school wants to know what helps students score higher.

> This is a practice dataset made up for this course, in the style of the data sets on Kaggle. The numbers are not real. Real files from kaggle.com work exactly the same way.

## What is in the file

- `student_id`: running number
- `gender`: female or male
- `group`: ethnic group code A to E
- `parent_education`: highest education of the parents
- `lunch`: standard or free/reduced
- `test_prep`: completed the preparation course or none
- `math, reading, writing`: scores out of 100

## Work step by step

Open a new notebook in the same folder as `students_performance.csv`. Do one step after each session, and write one sentence under every result.

1. **Session 18.** Load the file. Print shape, info, head and describe. Which columns have blanks?
2. **Session 19.** Filter: students with math above 90; female students with test_prep completed; the top 10 writing scores.
3. **Session 20.** Clean: drop the repeated rows, fill each blank score with the column median, and check with isna().sum().
4. **Session 21.** Group: average score by test_prep, by lunch and by parent_education. Which group scores highest?
5. **Session 23.** Chart: a histogram of math scores and a bar chart of the average score by test_prep.
6. **Session 24.** Seaborn: a box plot of math by group, and a heatmap of corr() for the three scores.
7. **Session 25.** EDA: write 5 findings. Does test preparation help? Does lunch type matter?

## Finish

Write a short report: the question, three findings with a chart each, the limits, and what you would do next (session 28).
