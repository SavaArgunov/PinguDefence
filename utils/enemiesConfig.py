ENEMY_TYPES = {
    "basic":  {"hp": 30,  "speed": 80.0,  "reward": 10, "armor": 0.0, "cost": 1},
    "fast":   {"hp": 20,  "speed": 120.0, "reward": 8,  "armor": 0.0, "cost": 1},
    "tank":   {"hp": 120, "speed": 55.0,  "reward": 25, "armor": 0.1, "cost": 3},
}

def scale_hp(base_hp: float, wave: int, etype: str) -> float:
    mult = (1 + 0.1 * wave) ** 1.15
    return base_hp * mult
def scale_reward(base_reward: int, wave: int, etype: str) -> int:
    return round(base_reward * (1 + 0.015 * wave))