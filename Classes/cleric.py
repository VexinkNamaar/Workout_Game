import random
from  Resources.characterclass import CharacterClass

class Cleric(CharacterClass):
    def __init__(self, name):
        super().__init__(name=name, health=90, attack=10, defense=10, speed=10)

    def level_up(self):
        super().level_up()
        self.speed += random.randint(2, 6)   # Clerics gain more speed on level up
        self.defense += random.randint(2, 6)   # Clerics gain more defense on level up