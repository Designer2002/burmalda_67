class Camera:
    def __init__(self):
        self.offset = [0, 0]

    def update(self, target):
        self.offset[0] = target.rect.centerx - 350
        self.offset[1] = target.rect.centery - 450

    def apply(self, rect):
        return rect.move(-self.offset[0], -self.offset[1])

    def apply_point(self, pos):
        return (pos[0] - self.offset[0], pos[1] - self.offset[1])