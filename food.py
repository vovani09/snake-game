import random


class Food:

    def __init__(self):
        self.size = 20
        self.x = random.randint(0, 29) * 20
        self.y = random.randint(0, 19) * 20