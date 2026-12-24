# Step 1: Why do we need loops?
# Session 5: Loops


# ==== Why do we need loops? ====
# A loop repeats a block of code. Without a loop, repeating a task means copying the
# same line again and again.

# ---- Without a loop ----
print("Hello")
print("Hello")
print("Hello")
print("Hello")
print("Hello")

# ---- With a loop: same result, and it still works for 5000 times ----
for i in range(5):
    print("Hello")
