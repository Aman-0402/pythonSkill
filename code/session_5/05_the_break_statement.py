# Step 5: The break statement
# Session 5: Loops


# ==== The break statement ====
# break stops the loop immediately and jumps to the first line after it.
# Without break it would print 1 to 5. With break it stops as soon as i is 3. A real use
# is searching: find the first multiple of 7.

# ---- Stop at 3 ----
for i in range(1, 6):
    if i == 3:
        break
    print(i)
print("Loop ended")

# ---- First multiple of 7 ----
for number in range(1, 20):
    if number % 7 == 0:
        print("First multiple of 7:", number)
        break
print("Loop ended")

# ==== while True with break ====
# while True repeats forever, so a break inside decides when to stop. This is a common
# pattern.
# Ask: What would the first program print without the break line?

# ---- Example ----
count = 0
while True:
    count += 1
    if count == 3:
        break
print(count)
