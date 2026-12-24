# movies_ratings

Films with budget and earnings (700 rows, blank ratings and budgets).

**Story:** A studio wants to know what makes a film rate well and earn well.

> This is a practice dataset made up for this course, in the style of the data sets on Kaggle. The numbers are not real. Real files from kaggle.com work exactly the same way.

## What is in the file

- `movie_id, title`: identifiers (titles are made up)
- `genre`: main genre
- `year`: release year
- `runtime_min`: length in minutes
- `budget_crore`: cost to make, in crore rupees
- `rating`: audience rating out of 10
- `votes`: number of ratings
- `box_office_crore`: earnings in crore rupees

## Work step by step

Open a new notebook in the same folder as `movies_ratings.csv`. Do one step after each session, and write one sentence under every result.

1. **Session 18.** Load it and look. How many films per genre (value_counts)?
2. **Session 19.** Filter: Drama films after 2015 with a rating above 7; the 10 highest box_office_crore.
3. **Session 20.** Clean: drop rows with no rating; fill blank budgets with the genre median.
4. **Session 21.** Group: average rating and total box office by genre and by year.
5. **Session 23.** Chart: films released per year (line), average rating by genre (bar).
6. **Session 24.** Seaborn: scatter of budget against box office coloured by genre; box plot of rating by genre.
7. **Session 25.** EDA: does a bigger budget mean a better film? Write 5 findings.

## Finish

Write a short report: the question, three findings with a chart each, the limits, and what you would do next (session 28).
