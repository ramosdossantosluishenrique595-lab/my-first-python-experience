import random

class Dice:
    def roll(self):
        roll1 = [1, 2, 3, 4, 5, 6]
        roll2 = [1, 2, 3, 4, 5, 6]
        print(f"({random.choice(roll1)}, {random.choice(roll2)})")

dice = Dice()
dice.roll()