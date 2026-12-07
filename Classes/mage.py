import random
from  Resources.characterclass import CharacterClass

class Mage(CharacterClass):
    def __init__(self, name):
        super().__init__(name=name, health=70, attack=25, defense=8, speed=5)

    def level_up(self):
        super().level_up()
        self.attack += random.randint(2, 10)  # Mages gain more attack on level up
        self.defense += random.randint(2, 6)   # Mages gain more defense    on level up

