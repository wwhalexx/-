from Gladiator import Gladiator, ArenaFight

gladiator1 = Gladiator("Кратос")
gladiator2 = Gladiator("Доместос")

arena = ArenaFight(gladiator1, gladiator2)
arena.fight_to_death()