import asyncio
from poke_env.player import Player, RandomPlayer

class MaxDamagePlayer(Player):
    def choose_move(self, battle):
        if battle.available_moves:
            best = max(battle.available_moves, key=lambda m: m.base_power)
            return self.create_order(best)
        return self.choose_random_move(battle)

async def main():
    fmt = "gen9randombattle"   # 팀 짤 필요 없는 포맷으로 먼저 테스트
    rand = RandomPlayer(battle_format=fmt)
    maxd = MaxDamagePlayer(battle_format=fmt)
    await maxd.battle_against(rand, n_battles=100)
    print(f"MaxDamage 승률: {maxd.n_won_battles}/100")

asyncio.run(main())