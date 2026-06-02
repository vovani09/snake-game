import pygame
from snake import Snake
pygame.init()

clock = pygame.time.Clock()

WIDTH = 600
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
snake = Snake()

running = True

while running:

    clock.tick(10)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    snake.move()

    screen.fill((0, 0, 0))
    pygame.draw.rect(
        screen,
        (0, 255, 0),
        (snake.x, snake.y, snake.size, snake.size)
    )

    pygame.display.update()

pygame.quit()