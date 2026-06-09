import numpy as np

die_sides = int(input("Enter the numebr of sides for the die (6/12):"))
die = range(1, die_sides)

num_rolls = int(input("Enter the number of times you want to roll the dice:"))

results = np.random.choice(die, size = num_rolls, replace=True)
print(results)