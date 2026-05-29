from platform_block import CirclePlatformBlock, PlatformBlock, Slope

TILE_SIZE = 40

class Level:
    def __init__(self, filename):
        self.platforms = []
        self.load_level(filename)

    def load_level(self, filename):
        with open(filename, "r") as f:
            for y, line in enumerate(f):
                for x, char in enumerate(line.rstrip("\n")):
                    if char == "-":
                        self.platforms.append(
                            PlatformBlock(x * TILE_SIZE, y * TILE_SIZE)
                        )
                    if char == "#":
                        self.platforms.append(
                            PlatformBlock(x * TILE_SIZE, y * TILE_SIZE)
                        )
                    if char == "O":
                        self.platforms.append(
                            CirclePlatformBlock(x * TILE_SIZE, y * TILE_SIZE)
                        )
                    if char == "/":
                        self.platforms.append(Slope(x * TILE_SIZE, y * TILE_SIZE, "/"))

                    if char == "\\":
                        self.platforms.append(Slope(x * TILE_SIZE, y * TILE_SIZE, "\\"))

    def draw(self, screen, camera):
        for p in self.platforms:
            p.draw(screen, camera)