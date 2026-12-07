from Classes.rogue import Rogue
from Classes.mage import Mage
from Classes.cleric import Cleric  
from Classes.paladin import Paladin
import os
import sys
import json
import time

SAVE_FILE = "characters.json"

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

def main():

    print("Welcome to the Workout Game!")
    name = input("Please enter your name: ")
    loaded_character = load_character(name)

    if loaded_character is None:
        print("New character! Creating...")
        time.sleep(1.5)
    else:
        print(f"Welcome back, {name}! Here are your current stats:")
        match loaded_character["class"]:
            case "Rogue":
                c = Rogue(name)
            case "Mage":
                c = Mage(name)
            case "Cleric":
                c = Cleric(name)
            case "Paladin":
                c = Paladin(name)
        c.from_dict(loaded_character)
        c.print_stats()
# Loop to create a new character if one doesn't exist
    while loaded_character is None:
        clear_screen()        
        print("To begin, please choose a character class:")
        print("1. Rogue")
        print("2. Mage")
        print("3. Cleric")
        print("4. Paladin")
        print("5. Exit")
        choice = int(input("Enter your choice: "))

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
                break
            case _:
                print("Invalid choice. Please try again.")
                continue
        clear_screen()
        print(f"You have chosen the {c.__class__.__name__} class. Here are your starting stats:")
        c.print_stats()
        save_character(c.to_dict())

        sys.exit() 

if __name__ == "__main__":
    main()
