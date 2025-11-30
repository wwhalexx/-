from Game import Game, RPG, Puzzle

games = [
    Game("Generic Game", "Action", 1500, 20, 6, 8),
    RPG("Elder World", 2500, 50),
    Puzzle("Logic Blocks", 500, 8)
]

for g in games:
    print("—" * 60)
    print(g.calculate())
    print(g.summary())
    print(g.platform())
    print(g.audience())
