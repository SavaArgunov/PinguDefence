import pygame as pg
from entities.Bullet import Bullet

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (60, 60, 60)
LIGHT = (200, 200, 200)
RED = (220, 70, 70)
GREEN = (60, 200, 90)
BLUE = (90, 160, 255)
YELLOW = (240, 210, 90)

class Tower:
    def __init__(self, cell_center):
        self.pos = pg.Vector2(cell_center)
        self.range = 150
        self.fire_cd = 0.5
        self.cooldown = 0.0

    def update(self, dt, enemies, bullets):
        self.cooldown -= dt
        target = None
        best = 1e9
        for e in enemies:
            if not e.alive:
                continue
            d = (e.pos - self.pos).length()
            if d <= self.range and d < best:
                best = d
                target = e
        if target and self.cooldown <= 0:
            bullets.append(Bullet(self.pos, target))
            self.cooldown = self.fire_cd

    def draw(self, surf):
        pg.draw.rect(surf, BLUE, (*self.pos - pg.Vector2(16,16), 32, 32), border_radius=6)
