from random import randint, choice

class Gladiator:
    def __init__(self, name: str, hp: int = 100):
        self.name = name
        self.hp = hp

    def set_name(self, new_name: str):
        self.name = new_name

    def attack_with_sword(self) -> int:
        return randint(10, 30)


class ArenaFight:
    def __init__(self, first_gladiator: Gladiator, second_gladiator: Gladiator):
        self.gl1 = first_gladiator
        self.gl2 = second_gladiator

    def fight_to_death(self):
        print(f"Бой начался!")
        while self.gl1.hp > 0 and self.gl2.hp > 0:
            attacker = choice([self.gl1, self.gl2])
            defender = self.gl2 if attacker == self.gl1 else self.gl1

            damage = attacker.attack_with_sword()
            defender.hp -= damage
            if defender.hp < 0:
                defender.hp = 0

            print(f"{attacker.name} атакует {defender.name} на {damage} урона", f"({defender.name}: {defender.hp} HP)")

        self.crowd_cheers()

    def crowd_cheers(self):
        # if self.gl1.hp <= 0 and self.gl2.hp <= 0:
        #     print("Ничья!")
        if self.gl1.hp <= 0:
            print(f"Победил {self.gl2.name}!")
        else:
            print(f"Победил {self.gl1.name}!")