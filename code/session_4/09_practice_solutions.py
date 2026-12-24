# Worked answers for the practice of session 4: Conditional Statements
# Show these after the class has tried.

# ==== Exercise 2 ====
# finish the program, change the year and press Run
year = 2024
# print "Leap year" or "Not a leap year"

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Leap year")
else:
    print("Not a leap year")
