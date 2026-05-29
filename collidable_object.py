import pygame
from platform_block import CirclePlatformBlock, Slope

GRAVITY = 0.5
FRICTION = 0.85
SLIDE_ACCEL = 1.2


class CollidableObject:
    def __init__(self, x, y, w, h, bounce):
        self.rect = pygame.Rect(x, y, w, h)
        self.vel = pygame.Vector2(0, 0)
        self.on_ground = False
        self.bounce = bounce
        self.angle = 0
        self.angular_vel = 0

    def physics_step(self, platforms):
        self.vel.y += GRAVITY

        steps = max(1, int(self.vel.length() / 6))
        steps = min(steps, 6)

        for _ in range(steps):
            # X
            self.rect.x += self.vel.x / steps
            self.collide_rect(platforms, "x")

            # Y
            self.rect.y += self.vel.y / steps
            self.on_ground = False
            self.collide_rect(platforms, "y")
            
            closest_slope = None
            closest_dist = float("inf")

            center = pygame.Vector2(self.rect.center)

            for p in platforms:
                if isinstance(p, Slope):
                    p1, p2 = p.p1, p.p2
                    line = p2 - p1
                    length = line.length()
                    if length == 0:
                        continue

                    t = max(0, min(1, (center - p1).dot(line) / (length ** 2)))
                    closest = p1 + line * t

                    dist = (center - closest).length()

                    if dist < closest_dist:
                        closest_dist = dist
                        closest_slope = p
                elif isinstance(p, CirclePlatformBlock):
                    self.collide_circle(p)

            # применяем только один склон
            if closest_slope:
                self.collide_slope(closest_slope)

    # ----------- ПРЯМОУГОЛЬНЫЕ ПЛАТФОРМЫ -----------

    def collide_rect(self, platforms, axis):
        for p in platforms:
            if isinstance(p, (Slope, CirclePlatformBlock)):
                continue

            if self.rect.colliderect(p.rect):
                if axis == "x":
                    if self.vel.x > 0:
                        self.rect.right = p.rect.left
                    else:
                        self.rect.left = p.rect.right

                    self.vel.x *= FRICTION

                else:  # Y
                    if self.vel.y > 0:
                        self.rect.bottom = p.rect.top
                        self.on_ground = True
                    else:
                        self.rect.top = p.rect.bottom

                    self.vel.y *= -self.bounce
                    self.vel.x *= FRICTION

    # ----------- СКЛОНЫ -----------

    def collide_slope(self, slope):
        p1, p2 = slope.p1, slope.p2
        center = pygame.Vector2(self.rect.center)

        line = p2 - p1
        length = line.length()
        if length == 0:
            return

        # ближайшая точка на линии
        t = max(0, min(1, (center - p1).dot(line) / (length ** 2)))
        closest = p1 + line * t

        delta = center - closest
        dist = delta.length()

        radius = self.rect.height / 2

        # 🔴 защита от микро-коллизий и деления на 0
        if dist < 0.0001 or dist < radius * 0.15:
            return

        if dist < radius:
            normal = delta.normalize()

            # 🔴 стабилизация острых углов /\ \/ 
            if abs(normal.y) < 0.25:
                normal.y = 0.25 if normal.y >= 0 else -0.25
                normal = normal.normalize()

            # 🔴 мягкое выталкивание (без телепорта)
            target = closest + normal * radius
            push_vec = target - center

            # ограничение силы выталкивания (чтобы не дергало)
            if push_vec.length() > 10:
                push_vec.scale_to_length(10)

            self.rect.center += push_vec * 0.4  # мягкость

            # касательная
            tangent = pygame.Vector2(-normal.y, normal.x).normalize()

            # --- РАЗБИВАЕМ СКОРОСТЬ ---
            vel_n_scalar = self.vel.dot(normal)
            vel_t_scalar = self.vel.dot(tangent)

            vel_t = tangent * vel_t_scalar

            # 🔴 отражаем ТОЛЬКО если реально врезаемся
            if vel_n_scalar < 0:
                # ограничиваем силу удара
                vel_n_scalar = max(vel_n_scalar, -15)
                vel_n = normal * vel_n_scalar * self.bounce
            else:
                vel_n = pygame.Vector2(0, 0)

            # 🔴 гравитация вдоль склона
            gravity_vec = pygame.Vector2(0, GRAVITY)
            gravity_t = tangent * gravity_vec.dot(tangent)

            # 🔴 финальная скорость
            self.vel = (
                vel_t * FRICTION +     # трение
                gravity_t * SLIDE_ACCEL -  # скольжение
                vel_n                 # отскок
            )

            self.on_ground = True

    # ----------- КРУГИ -----------

    def collide_circle(self, circle):
        center = pygame.Vector2(self.rect.center)
        delta = center - circle.pos
        dist = delta.length()

        radius = circle.radius + self.rect.height / 2

        if dist < radius:
            normal = delta.normalize()
            self.rect.center = circle.pos + normal * radius

            tangent = pygame.Vector2(-normal.y, normal.x).normalize()

            vel_n = normal * self.vel.dot(normal)
            vel_t = tangent * self.vel.dot(tangent)

            gravity_vec = pygame.Vector2(0, GRAVITY)
            gravity_t = tangent * gravity_vec.dot(tangent)

            self.vel = (
                vel_t * FRICTION +
                gravity_t * SLIDE_ACCEL -
                vel_n * self.bounce
            )

            if normal.y > 0.5:
                self.on_ground = True

    def spin_on_fall(self):
        if not self.on_ground:
            self.angular_vel = self.vel.x / self.radius
            self.angle += self.angular_vel
        if abs(self.vel.x) < 0.1:
            self.angle *= 0.8
