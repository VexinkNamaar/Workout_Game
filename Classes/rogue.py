import random

from  Resources.characterclass import CharacterClass

class Rogue(CharacterClass):
    def __init__(self, name):
        super().__init__(name=name, health=80, attack=20, defense=5, speed=10)

        def level_up(self):
            super().level_up()
            self.attack += random.randint(2, 6)  # Rogues gain more attack on level up
            self.speed += random.randint(2, 6)   # Rogues gain more speed on level up

        