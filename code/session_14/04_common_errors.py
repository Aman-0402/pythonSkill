# Step 4: Common errors
# Session 14: Exception Handling


# ==== Common errors ====
# This box causes each of these on purpose, catches it, and prints the name of the
# error.
# SyntaxError cannot be caught: A SyntaxError happens before the program runs, so a try
# block cannot catch it in the same file. Fix the code instead.

# ---- Example ----
tests = [
    lambda: print(total),
    lambda: "5" + 3,
    lambda: int("abc"),
    lambda: 10 / 0,
    lambda: [1, 2][5],
    lambda: {"a": 1}["b"],
    lambda: "hi".push(1),
    lambda: open("nope.txt"),
    lambda: __import__("mathh"),
]

for test in tests:
    try:
        test()
    except Exception as e:
        print(type(e).__name__, "-", e)
