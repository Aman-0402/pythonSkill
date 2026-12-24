# Step 3: else and finally
# Session 14: Exception Handling


# ==== else and finally ====
# - else keeps the "everything went well" code separate from the risky line.
# - finally is for clean-up: closing a file, saying goodbye, releasing something.

# ---- Example ----
def show(x):
    try:
        result = 10 / x
    except ZeroDivisionError:
        print("error")
    else:
        print("result is", result)
    finally:
        print("done")

show(2)
print("---")
show(0)

# ==== finally runs even with return ====

# ---- Work out the output first, then press Run to check ----
def test():
    try:
        return "from try"
    finally:
        print("finally runs first")

print(test())
