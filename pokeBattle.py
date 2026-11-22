from src.Interface import Interface
from src.Storage import Storage
from src.Player import Player
from src.Pokemon import Pokemon

# In the distance three towers shines. They are calling you, from the deep darkness, from the highest in the heaven and from far away in the horizons
# ["1. Let me be consumed by the darkness", "2. I want to walk through the heavens", "3. Behind the sun are hidden my secrets"]

# get option function
def get_option(max_option = 2, text = "Option"):
    option = int(input(f" +- {text}: "))

    if option > max_option:
        raise ValueError
    return option

# options
def play_game():
    pass

def versus():
    # in the versus mode we gonna have a temp player class that will recieve
    # three pokemons (the player can choose), the enemie will be a PC and
    # will get 3 random pokemons, and like that the game will works
    pass

def settings():
    pass

# just space
def space():
    print("\n"*40)

interface = Interface()
storage = Storage()
player = Player()
pokemon = Pokemon()

storage.verify_folders()

while True:
    space()
    interface.display_option_menu(['1. Play', '2. Versus', '3. Settings', '4. Exit'])
    print()

    try:
        option = get_option(4)
    except ValueError:
        interface.display_message("Invalid option...")
        input("...")
        continue

    if option == 4:
        break

    match option: 
        case 1: # play
            play_game()
        case 2: # versus
            versus()
        case 3: # settings
            settings()
        case _: # else
            interface.display_message("Invalid option...")
    
