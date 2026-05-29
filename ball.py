import pygame

from collidable_object import CollidableObject


class Ball(CollidableObject, pygame.sprite.Sprite):
    def __init__(self, x, y, vx, vy, image_path, radius=20):
        super().__init__(x, y, radius*2, radius*2, 0.85)
        self.radius = radius
        self.image = pygame.transform.scale(pygame.image.load(image_path), (radius*2, radius*2))
        self.spawn_time = pygame.time.get_ticks()
        self.pickable_delay = 2000  # 2 секунды
        self.vel = pygame.Vector2(vx, vy)

    def update(self, platforms):
        self.physics_step(platforms)
        self.spin_on_fall()

    def draw(self, screen, camera):
        rotated = pygame.transform.rotate(self.image, -self.angle)
        rect = rotated.get_rect(center=camera.apply(self.rect).center)
        screen.blit(rotated, rect)
    def can_be_picked(self):
        return pygame.time.get_ticks() - self.spawn_time > self.pickable_delay