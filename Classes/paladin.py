import random
from  Resources.characterclass import CharacterClass

class Paladin(CharacterClass):
    def __init__(self, name):
        super().__init__(name=name, health=120, attack=10, defense=15, speed=5)

    def level_up(self):
        super().level_up()
        self.health += random.randint(10, 20)  # Paladins gain more health on level up
        self.defense += random.randint(2, 6)   # Paladins gain more defense on level up