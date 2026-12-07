import random
from Resources.xp_calc import total_xp_for_next_level,xp_to_next_level
from Resources.constants import MAX_LEVEL


class CharacterClass():
    def __init__(self, name, health, attack, defense, speed,xp=0, level=1):
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        self.speed = speed
        self.current_xp = xp
        self.total_xp = xp
        self.level = level

    def level_up(self):
        if self.level < MAX_LEVEL:
            self.current_xp -= xp_to_next_level(self.level)  
            self.level += 1
            self.health += random.randint(5,10)
            self.attack += random.randint(1,3)
            self.defense += random.randint(1,3)
            self.speed += random.randint(1,2)
            self.current_xp -= xp_to_next_level(self.level)  

    def print_stats(self):
        print("===============================")
        print(f"Character Stats for {self.name}:")
        print(f"Class: {self.__class__.__name__}")
        print(f"Level: {self.level}")
        print(f"Health: {self.health}")
        print(f"Attack: {self.attack}")
        print(f"Defense: {self.defense}")
        print(f"Speed: {self.speed}")
        print(f"Current XP: {self.current_xp}")
        print(f"Total XP: {self.total_xp}")
        print("===============================")

    def to_dict(self):
        return {
            "name": self.name,
            "class": self.__class__.__name__,  # Store the class name for later reconstruction
            "health": self.health,
            "attack": self.attack,
            "defense": self.defense,
            "speed": self.speed,
            "current_xp": self.current_xp,
            "total_xp": self.total_xp,
            "level": self.level 
            }

    def from_dict(self, data):
        self.name = data["name"]
        self.health = data["health"]
        self.attack = data["attack"]
        self.defense = data["defense"]
        self.speed = data["speed"]
        self.current_xp = data["current_xp"]
        self.total_xp = data["total_xp"]
        self.level = data["level"]