import pygame
import math
from ball import Ball

BALL_6_PATH = "data/ball_6.webp"
BALL_7_PATH = "data/ball_7.webp"

class Cannon (pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("data/cannon.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (70, 50))
        self.base = pygame.Rect(x, y, 70, 50)
        self.angle = 0
        self.rect = self.base

        self.loaded = 2

        # 🔥 новое
        self.cooldown = 500  # 0.5 секунды (мс)
        self.last_shot_time = 0

        self.shots_left = 0  # сколько шаров осталось выстрелить

    def update(self):
        self.angle += 1

    def shoot(self):
        if self.loaded < 2:
            return

        # запускаем очередь выстрелов
        self.loaded = 0
        self.shots_left = 2
        self.last_shot_time = pygame.time.get_ticks()

    def process_shooting(self):
        balls = []

        if self.shots_left <= 0:
            return balls

        now = pygame.time.get_ticks()

        if now - self.last_shot_time >= self.cooldown:
            rad = math.radians(self.angle)

            vx = math.cos(rad) * 40
            vy = -math.sin(rad) * 40

            path = BALL_6_PATH if self.shots_left == 2 else BALL_7_PATH
            balls.append(
                Ball(self.base.centerx, self.base.top, vx, vy, path)
            )

            self.shots_left -= 1
            self.last_shot_time = now

        return balls

    def load(self):
        if self.loaded < 2:
            self.loaded += 1

    def draw(self, screen, camera):
        rotated_image = pygame.transform.rotate(self.image, self.angle)
        new_rect = rotated_image.get_rect(center=self.rect.center)
        screen.blit(rotated_image, camera.apply(new_rect))  