class Snake:

    def __init__(self):
        self.x = 100
        self.y = 100
        self.size = 20

        self.dx = 20
        self.dy = 0

    def move(self):
        self.x += self.dx
        self.y += self.dy