# Step 4: The while loop
# Session 5: Loops


# ==== The while loop ====
# Python checks the condition before every round. While it is True, the block runs
# again. When it becomes False, the loop ends.
# - Start the counter before the loop (count = 1).
# - Test it in the condition (count <= 5).
# - Change it inside the loop (count += 1). Without this the loop never ends.

# ---- Counting with while ----
count = 1
while count <= 5:
    print(count)
    count += 1
print("Done")

# ==== The loop may run zero times ====
# If the condition is False at the very start, the block never runs.

# ---- Example ----
count = 10
while count <= 5:
    print("This never prints")
print("Finished")

# ==== Sum of the digits of a number ====
# Two small tools first: n % 10 is the last digit, and n // 10 removes the last digit.
# Now repeat that in a loop and add up every digit:
# Ask: In the digits program, what are the values of n after each round?

# ---- Last digit and the rest ----
n = 1234
print(n % 10)
print(n // 10)

# ---- Example ----
n = 1234
total = 0
while n > 0:
    total += n % 10
    n //= 10
print(total)
