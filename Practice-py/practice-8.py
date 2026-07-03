import random

die1 = random.randint(0, 4)
die2 = random.randint(0, 4)
total = die1 + die2

while total != 2:
    print("Nope")
    die1 = random.randint(0, 4)
    die2 = random.randint(0, 4)
    total = die1 + die2

print("Snake eyes!")
