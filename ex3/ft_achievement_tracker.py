import random


ITEMS: list[str] = ['Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner', 'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable', 'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind', 'Boss Slayer']

def gen_player_achievements() -> set[str]:
    count: int = random.randint(1, len(ITEMS))
    return set(random.sample(ITEMS, count))

class Player:
    def __init__(self, name: str, achieve: set[str]) -> None:
        self.name = name
        self.achieve = achieve

    def show(self) -> None:
        print(f"Player {self.name}: {self.achieve}")

    def only_has(self, others: list['Player']) -> set[str]:
        return self.achieve.difference(*(p.achieve for p in others))

    def missing(self) -> set[str]:
        return set(ITEMS).difference(self.achieve)

if __name__ == '__main__':
    players: list[Player] = [
        Player("Alice", gen_player_achievements()),
        Player("Bob", gen_player_achievements()),
        Player("Charlie", gen_player_achievements()),
        Player("Dylan", gen_player_achievements()),
    ]
    for p in players:
            p.show()
    print("\n")

    all_distinct: set[str] = set().union(*(p.achieve for p in players))
    print(f"All distinct achievements: {all_distinct}\n")

    common: set[str] = players[0].achieve.intersection(
        *(p.achieve for p in players[1:])
    )
    print(f"Common achievements: {common}\n")

    for p in players:
        others: list[Player] = [o for o in players if o is not p]
        print(f"Only {p.name} has: {p.only_has(others)}")
    print("\n")

    for p in players:
            print(f"{p.name} is missing: {p.missing()}")
