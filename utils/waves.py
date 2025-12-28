import random
from utils.enemiesConfig import ENEMY_TYPES, scale_hp, scale_reward
from entities.Enemy import Enemy

class EnemyFactory:
    @staticmethod
    def create(etype: str, wave: int) -> Enemy:
        cfg = ENEMY_TYPES[etype]
        hp = scale_hp(cfg["hp"], wave, etype)
        rw = scale_reward(cfg["reward"], wave, etype)
        return Enemy(etype, hp=hp, speed=cfg.get("speed", 0.0), reward=rw, armor=cfg.get("armor", 0.0))

class WaveComposer:
    def __init__(self):
        self.weights = {"basic": 4, "fast": 3, "tank": 1}

    def wave_budget(self, wave: int) -> int:
        return 12 + int(1.8 * wave + max(0, (wave // 5) * 3))

    def spawn_delay_for(self, wave: int) -> float:
        return max(0.65 - 0.01 * wave, 0.18)

    # def is_boss(self, wave: int) -> bool:
    #     return wave > 0 and wave % 7 == 0

    def compose(self, wave: int) -> list[str]:
    #     if self.is_boss(wave):
    #         pattern = ["tank"] * 3 + ["shield"] * 3 + ["basic"] * 6
    #         return pattern

        budget = self.wave_budget(wave)
        types = list(ENEMY_TYPES.keys())
        weights = [self.weights.get(t,1) for t in types]
        result: list[str] = []

        per_type_caps = {t: 0 for t in types}
        caps = {"basic": 999, "fast": 12 + wave//3, "tank": 4 + wave//6, "shield": 8 + wave//4}

        attempts = 0
        while budget > 0 and attempts < 500:
            attempts += 1
            etype = random.choices(types, weights=weights, k=1)[0]
            cost = ENEMY_TYPES[etype]["cost"]
            if cost > budget:
                cheap = [t for t in types if ENEMY_TYPES[t]["cost"] <= budget]
                if not cheap: break
                etype = random.choice(cheap)
                cost = ENEMY_TYPES[etype]["cost"]

            if per_type_caps[etype] >= caps[etype]:
                continue

            result.append(etype)
            per_type_caps[etype] += 1
            budget -= cost

        for i in range(0, len(result), 5):
            random.shuffle(result[i:i+5])
        return result

    def spawn_queue(self, wave: int) -> list[tuple[str, float]]:
        types = self.compose(wave)
        base_delay = self.spawn_delay_for(wave)
        queue: list[tuple[str,float]] = []
        for i, et in enumerate(types):
            jitter = random.uniform(-0.05, 0.05)
            delay = max(0.12, base_delay + jitter)
            queue.append((et, delay))
        return queue