import pygame

class PlatformBlock(pygame.sprite.Sprite):
    def __init__(self, x, y, w=40, h=40, move=None):
        super().__init__()
        self.image = pygame.image.load("data/block.webp").convert_alpha()
        self.image = pygame.transform.scale(self.image, (w, h))
        self.rect = pygame.Rect(x, y, w, h)

        self.move = move  # ("horizontal", range, speed)
        self.start_pos = (x, y)
        self.direction = 1
        self.speed = 2

    def update(self):
        if not self.move:
            return

        axis, dist = self.move

        if axis == "horizontal":
            self.rect.x += self.speed * self.direction
            if abs(self.rect.x - self.start_pos[0]) > dist:
                self.direction *= -1

        if axis == "vertical":
            self.rect.y += self.speed * self.direction
            if abs(self.rect.y - self.start_pos[1]) > dist:
                self.direction *= -1

    def draw(self, screen, camera):
        screen.blit(self.image, camera.apply(self.rect))

class CirclePlatformBlock:
    def __init__(self, x, y, radius=20):
        self.pos = pygame.Vector2(x + radius, y + radius)
        self.radius = radius

    def draw(self, screen, camera):
        p = camera.apply_point(self.pos)
        pygame.draw.circle(screen, (180, 180, 255), p, self.radius)

class Slope:
    def __init__(self, x, y, direction):
        self.rect = pygame.Rect(x, y, 40, 40)
        self.direction = direction

        if direction == "/":
            self.p1 = pygame.Vector2(x, y + 40)
            self.p2 = pygame.Vector2(x + 40, y)
        else:
            self.p1 = pygame.Vector2(x, y)
            self.p2 = pygame.Vector2(x + 40, y + 40)

    def draw(self, screen, camera):
        pygame.draw.line(
            screen,
            (255, 255, 255),
            camera.apply_point(self.p1),
            camera.apply_point(self.p2),
            3
        )