# cricket_batting

Batting records of 400 made-up players (blank balls_faced).

**Story:** A team wants to find its most valuable batters.

> This is a practice dataset made up for this course, in the style of the data sets on Kaggle. The numbers are not real. Real files from kaggle.com work exactly the same way.

## What is in the file

- `player, team, role`: who they are (names are made up)
- `matches, innings`: how many they played
- `runs, balls_faced`: total runs and balls faced
- `fours, sixes`: boundaries hit
- `strike_rate`: runs per 100 balls

## Work step by step

Open a new notebook in the same folder as `cricket_batting.csv`. Do one step after each session, and write one sentence under every result.

1. **Session 18.** Load it and look. How many players per role and per team?
2. **Session 19.** Filter: players with more than 3000 runs; the 10 highest strike_rate among players with 1000+ runs.
3. **Session 20.** Clean: fill blank balls_faced using runs / strike_rate * 100. Add an "average" column = runs / innings.
4. **Session 21.** Group: total runs and mean strike_rate by team and by role.
5. **Session 23.** Chart: a bar chart of total runs by team; a histogram of strike_rate.
6. **Session 24.** Seaborn: scatter of average against strike_rate coloured by role; box plot of runs by role.
7. **Session 25.** EDA: who are the top 5 batters and why? Write 5 findings.

## Finish

Write a short report: the question, three findings with a chart each, the limits, and what you would do next (session 28).
