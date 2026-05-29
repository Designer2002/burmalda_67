import pygame

from level import Level
from player import Player
from cannon import Cannon
from camera import Camera

pygame.init()
screen = pygame.display.set_mode((1000, 750))
clock = pygame.time.Clock()

level = Level("level.txt")
player = Player(1400, 100)
cannon = Cannon(1460, 820)
camera = Camera()

balls = []

running = True
while running:
    dt = clock.tick(60)

    events = pygame.event.get()
    keys = pygame.key.get_pressed()
    for e in events:
        if e.type == pygame.QUIT:
            running = False

    player.update(level.platforms, balls, cannon, keys, events)
    cannon.update()

    for b in balls:
        b.update(level.platforms)

    camera.update(player)

    screen.blit(pygame.image.load("data/background.png").convert(), (0, 0))

    level.draw(screen, camera)
    cannon.draw(screen, camera)

    for b in balls:
        b.draw(screen, camera)

    player.draw(screen, camera)

    pygame.display.flip()

pygame.quit()