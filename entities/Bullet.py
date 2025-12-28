import pygame as pg
from entities.Enemy import Enemy

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (60, 60, 60)
LIGHT = (200, 200, 200)
RED = (220, 70, 70)
GREEN = (60, 200, 90)
BLUE = (90, 160, 255)
YELLOW = (240, 210, 90)

class Bullet:
    def __init__(self, pos, target):
        self.pos = pg.Vector2(pos)
        self.target = target
        self.speed = 320.0
        self.r = 4
        self.dead = False
        self.damage = 10

    def update(self, dt):
        if (not self.target.alive) or self.target.reached_base():
            self.dead = True
            return
        dirv = self.target.pos - self.pos
        dist = dirv.length()
        if dist < self.target.r:
            self.target.take_damage(self.damage)
            self.dead = True
            return
        if dist > 0:
            self.pos += dirv.normalize() * self.speed * dt

    def draw(self, surf):
        pg.draw.circle(surf, YELLOW, tuple(self.pos), self.r)