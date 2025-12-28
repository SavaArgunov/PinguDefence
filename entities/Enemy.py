import pygame as pg
import sys


W, H = 960, 540
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (60, 60, 60)
LIGHT = (200, 200, 200)
RED = (220, 70, 70)
GREEN = (60, 200, 90)
BLUE = (90, 160, 255)
YELLOW = (240, 210, 90)


PATH = [(0, 240), (200, 240), (200, 120), (500, 120), (500, 400), (W - 40, 400)]

class Enemy:
    def __init__(self, etype: str, hp: float, speed: float, reward: int, armor: float = 0.0):
        self.type = etype
        self.r = 14
        self.speed = float(speed)
        self.hp = float(hp)
        self.max_hp = float(hp)
        self.armor = float(armor)
        self.reward = int(reward)
        self.pos = pg.Vector2(PATH[0])
        self.iwp = 1
        self.alive = True

    def update(self, dt: float):
        if self.iwp >= len(PATH): return
        target = pg.Vector2(PATH[self.iwp])
        dirv = target - self.pos
        dist = dirv.length()
        if dist < 1:
            self.iwp += 1
            return
        if dist > 0:
            self.pos += dirv.normalize() * self.speed * dt

    def take_damage(self, dmg: float):
        # простая броня: понижает входящий урон
        self.hp -= max(0.0, dmg * (1.0 - self.armor))
    def reached_base(self):
        return self.iwp >= len(PATH)

    def draw(self, surf):
        if self.type == "basic":
            color = RED
        elif self.type == "fast":
            color = LIGHT
        elif self.type == "tank":
            color = GREY
        pg.draw.circle(surf, color, self.pos.xy, self.r)
        # HP-бар
        w = 28
        ratio = max(self.hp, 0) / self.max_hp
        base = self.pos - pg.Vector2(w / 2, self.r + 10)
        pg.draw.rect(surf, (0, 0, 0), (base.x, base.y, w, 5))
        pg.draw.rect(surf, (60, 200, 90), (base.x, base.y, w * ratio, 5))
