# Step 4: The random module
# Session 12: Modules and Packages


# ==== The random module ====
# The random module makes random numbers and choices: games, quizzes, passwords,
# samples.
# The numbers change every run, so this box prints different things each time you press
# Run.

# ---- Example ----
import random

print(random.randint(1, 6))
print(random.choice(["red", "green", "blue"]))
print(random.random())

# ==== shuffle and sample ====
# - shuffle changes the list and returns None. Do not write cards =
#   random.shuffle(cards).
# - sample never repeats an item, so it is good for lottery numbers or picking winners.

# ---- Example ----
import random

cards = ["A", "K", "Q", "J", "10"]
random.shuffle(cards)
print(cards)

print(random.sample(range(1, 50), 6))
