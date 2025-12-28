import sys
import pygame as pg
from entities.Enemy import Enemy
from entities.Tower import Tower
from utils.waves import WaveComposer, EnemyFactory

W, H = 960, 540
FPS = 60
GRID = 48
FONT_NAME = pg.font.get_default_font()

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (60, 60, 60)
LIGHT = (200, 200, 200)
RED = (220, 70, 70)
GREEN = (60, 200, 90)
BLUE = (90, 160, 255)
YELLOW = (240, 210, 90)

PATH = [(0, 240), (200, 240), (200, 120), (500, 120), (500, 400), (W - 40, 400)]

START_LIVES = 10
START_MONEY = 200
TOWER_COST = 50


def snap_to_grid(mouse_pos):
    gx = int(mouse_pos[0] // GRID)
    gy = int(mouse_pos[1] // GRID)
    cx = gx * GRID + GRID // 2
    cy = gy * GRID + GRID // 2
    return (gx, gy), (cx, cy)

def is_path_cell(cell):
    cx = cell[0] * GRID + GRID//2
    cy = cell[1] * GRID + GRID//2
    p = pg.Vector2(cx, cy)
    for i in range(len(PATH)-1):
        a = pg.Vector2(PATH[i])
        b = pg.Vector2(PATH[i+1])
        ap = p - a
        ab = b - a
        t = max(0, min(1, ap.dot(ab) / (ab.length_squared() or 1)))
        closest = a + ab * t
        if (p - closest).length() < GRID*0.6:
            return True
    return False

def draw_grid(surf):
    for x in range(0, W, GRID):
        pg.draw.line(surf, GREY, (x, 0), (x, H))
    for y in range(0, H, GRID):
        pg.draw.line(surf, GREY, (0, y), (W, y))

def draw_path(surf):
    pg.draw.lines(surf, LIGHT, False, PATH, 10)

def main():
    pg.init()
    screen = pg.display.set_mode((W, H))
    pg.display.set_caption("Mini TD (Pygame)")
    clock = pg.time.Clock()
    font = pg.font.SysFont(FONT_NAME, 20)

    enemies = []
    bullets = []
    towers = []

    wave = 1
    composer = WaveComposer()
    spawn_q = composer.spawn_queue(wave)
    spawn_idx = 0
    spawn_timer = spawn_q[0][1] if spawn_q else 0.0
    between_waves = 3.0
    bw_timer = 0.0
    enemies = []

    money = START_MONEY
    lives = START_LIVES

    occupied = set()

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for e in pg.event.get():
            if e.type == pg.QUIT:
                running = False
            elif e.type == pg.MOUSEBUTTONDOWN and e.button == 1:
                cell, center = snap_to_grid(pg.mouse.get_pos())
                if 0 <= center[0] < W and 0 <= center[1] < H:
                    if cell not in occupied and not is_path_cell(cell) and money >= TOWER_COST:
                        towers.append(Tower(center))
                        occupied.add(cell)
                        money -= TOWER_COST

        if spawn_idx < len(spawn_q):
            spawn_timer -= dt
            if spawn_timer <= 0:
                etype, _ = spawn_q[spawn_idx]
                enemies.append(EnemyFactory.create(etype, wave))
                spawn_idx += 1
                if spawn_idx < len(spawn_q):
                    spawn_timer = spawn_q[spawn_idx][1]
        else:
            if not any(e.alive for e in enemies):
                bw_timer -= dt
                if bw_timer <= 0:
                    wave += 1
                    spawn_q = composer.spawn_queue(wave)
                    spawn_idx = 0
                    spawn_timer = spawn_q[0][1] if spawn_q else 0.0
                    bw_timer = between_waves

        for t in towers:
            t.update(dt, enemies, bullets)

        for b in bullets:
            b.update(dt)

        for en in enemies:
            if en.alive:
                en.update(dt)
                if en.hp <= 0:
                    en.alive = False
                    print(en.reward)
                    money += en.reward
                elif en.reached_base():
                    en.alive = False
                    lives -= 1

        bullets = [b for b in bullets if not b.dead]
        enemies = [e for e in enemies if e.alive]

        screen.fill((25, 25, 28))
        draw_grid(screen)
        draw_path(screen)

        for t in towers:
            t.draw(screen)
        for b in bullets:
            b.draw(screen)
        for en in enemies:
            en.draw(screen)

        # HUD
        hud = f"Wave: {wave}   Lives: {lives}   $: {money}   Towers: {len(towers)} (ЛКМ — поставить, {TOWER_COST}$)"
        text = font.render(hud, True, WHITE)
        screen.blit(text, (12, 10))

        if lives <= 0:
            game_over = font.render("GAME OVER — нажми ESC для выхода", True, WHITE)
            screen.blit(game_over, (W//2 - game_over.get_width()//2, H//2))
        pg.display.flip()

        keys = pg.key.get_pressed()
        if keys[pg.K_ESCAPE]:
            running = False

    pg.quit()
    sys.exit()

if __name__ == "__main__":
    main()