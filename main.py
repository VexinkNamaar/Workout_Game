from Resources.constants import SAVE_FILE
from Classes.rogue import Rogue
from Classes.mage import Mage
from Classes.cleric import Cleric  
from Classes.paladin import Paladin
import os
import sys
import json
import time
CLASSES = {"Rogue": Rogue, "Mage": Mage, "Cleric": Cleric, "Paladin": Paladin}

def load_all():
    if not os.path.exists(SAVE_FILE):
        return {}
    with open(SAVE_FILE, "r") as f:
        return json.load(f)

def save_character(character):
    data = load_all()
    data[character["name"]] = character
    with open(SAVE_FILE, "w") as f:
        json.dump(data, f, indent=4)

def load_character(name):
    return load_all().get(name)   # None if not found

def clear_screen():
    # Clear the console screen based on the operating system
    if os.name == 'nt':  # For Windows
        os.system('cls')
    else:  # For macOS and Linux
        os.system('clear')

def character_create(choice, name):
    match choice:
        case 1:
            c = Rogue(name)
        case 2:
            c = Mage(name)
        case 3:
            c = Cleric(name)
        case 4:
            c = Paladin(name)        
        case 5:
            print("Thanks for playing!")
            sys.exit()
    return c

def choose_character_class(name):
    while True:
        try:
            clear_screen()        
            print(f"To begin {name}, please choose a character class:")
            print("1. Rogue")
            print("2. Mage")
            print("3. Cleric")
            print("4. Paladin")
            print("5. Exit")
            choice = int(input("Enter your choice: "))
        except ValueError:
            choice = None
            print("Invalid input. Please enter a number between 1 and 5.")
        if choice in (1, 2, 3, 4, 5):
            return character_create(choice, name)
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")
        time.sleep(1.5)

def main():

    print("Welcome to the Workout Game!")
    name = input("Please enter your name: ").capitalize().strip()
    loaded_character = load_character(name)

    if loaded_character is None:
        print("New character! Creating...")
        time.sleep(1.5)
        c = choose_character_class(name)
        print(f"You have chosen the {c.__class__.__name__} class. Here are your starting stats:")
        c.print_stats()
    else:
        print(f"Welcome back, {name}! Here are your current stats:")
        class_name = loaded_character["class"]
        if class_name in CLASSES:
            c = CLASSES[class_name](name)
            c.from_dict(loaded_character)
        else:
            print("Unknown class. Starting a new character.")
            choose_character_class(name)
        c.print_stats()
# Loop to create a new character if one doesn't exist
    save_character(c.to_dict())

    sys.exit() 

if __name__ == "__main__":
    main()
