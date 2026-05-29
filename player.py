import pygame
from collidable_object import CollidableObject

PLAYER_SIZE = pygame.Vector2(40, 60)

class Player(CollidableObject, pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_SIZE[0], PLAYER_SIZE[1], 0.25)
        # Анимация
        self.frames = [pygame.image.load(f"data/player/walkcolor{i:04d}.png") for i in range(1, 12)]
        self.frame_index = 0.0
        self.animation_speed = 0.3
        self.image = pygame.transform.scale(self.frames[0], (PLAYER_SIZE[0], PLAYER_SIZE[1]))
        self.idle = pygame.transform.scale(pygame.image.load("data/player/spawn0052.png"), (PLAYER_SIZE[0]*1.05, PLAYER_SIZE[1]*1.05))
        
        # Физика
        self.rect = pygame.Rect(x, y, PLAYER_SIZE[0], PLAYER_SIZE[1])
        self.vel = pygame.Vector2(0, 0)
        self.speed = 5
        self.jump_power = -15

        self.on_ground = False
        self.holding = None
    def update(self, platforms, balls, cannon, keys, events):
        # 0. Анимация 
        if self.vel.x > 0:
            self.frame_index += self.animation_speed
            if self.frame_index >= len(self.frames):
                self.frame_index = 0
            self.image = self.frames[int(self.frame_index)]
            self.image = pygame.transform.scale(self.image, (PLAYER_SIZE[0], PLAYER_SIZE[1]))
        elif self.vel.x < 0 and self.vel.x < 0.01:
            self.frame_index += self.animation_speed
            if self.frame_index >= len(self.frames):
                self.frame_index = 0
            self.image = pygame.transform.flip(self.frames[int(self.frame_index)], True, False)
            self.image = pygame.transform.scale(self.image, (PLAYER_SIZE[0], PLAYER_SIZE[1]))
        else:
            self.frame_index = 10
            self.image = self.frames[int(self.frame_index)]
            self.image = self.idle

        #приблизить скорость к 0 если затухает
        if self.vel.x <= 1.1:
            self.vel.x = 0
        # --- input ---
        if abs(self.vel.x) <= self.speed:
            if keys[pygame.K_a]:
                self.vel.x = -self.speed
            elif keys[pygame.K_d]:
                self.vel.x = self.speed

        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w and self.on_ground:
                    self.vel.y = self.jump_power

                elif event.key == pygame.K_g and not self.holding:
                    for b in balls:
                        if self.rect.colliderect(b.rect) and b.can_be_picked():
                            self.holding = b
                            balls.remove(b)
                            break

                elif event.key == pygame.K_s and self.rect.colliderect(cannon.base):
                    cannon.shoot()
                    if cannon.loaded == 0:
                        self.vel.x = -10 if self.vel.x > 0 else 10
                        self.vel.y = -50

        # --- carry ---
        if self.holding:
            self.holding.rect.center = self.rect.center
            if self.rect.colliderect(cannon.base):
                cannon.load()
                self.holding = None

        # --- physics ---
        self.physics_step(platforms)


        balls.extend(cannon.process_shooting())
    
    def draw(self, screen, camera):
        rotated = pygame.transform.rotate(self.image, -self.angle)
        rect = rotated.get_rect(center=camera.apply(self.rect).center)
        screen.blit(rotated, rect)