# Step 10: Functions calling functions
# Session 10: Functions


# ==== Functions calling functions ====
# Small functions can be combined. Each one does one job.

# ---- Example ----
def average(marks):
    return sum(marks) / len(marks)

def grade(avg):
    if avg >= 85:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 50:
        return "C"
    return "F"

def report(name, marks):
    avg = average(marks)
    return f"{name}: {avg:.1f} ({grade(avg)})"

print(report("Aman", [90, 80, 70]))
print(report("Ankit", [85, 95, 88]))

# ==== A function that calls itself ====
# A function can call itself. This is called recursion. It needs a stopping case, or it
# never ends.

# ---- Example ----
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
