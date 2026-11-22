from src.Interface import Interface
from src.Storage import Storage
from src.Player import Player
from src.Pokemon import Pokemon
from src.enums.Messages import Messages

# In the distance three towers shines. They are calling you, from the deep darkness, from the highest in the heaven and from far away in the horizons
# ["1. Let me be consumed by the darkness", "2. I want to walk through the heavens", "3. Behind the sun are hidden my secrets"]

# get option function
def get_option(max_option = 2, text = "Option"):
    option = int(input(f" +- {text}: "))

    if option < 1:
        raise ValueError

    if option is not None and option > max_option:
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

def settings(): # to edit or create all things
    def some(sub_option, settings_category, options_list):
        if sub_option == 1 or sub_option == 2: # view and edit
            storage.get_datas_in_folder(f"{settings_category}")
        else: # Create
            interface.display_head_interface()
            print()
            # here we get the name
            name = str(input(" +- Name: "))
            print()

            # select option logic works with multy options list
            option = []
            for options in options_list:
                options_formatted = []

                for item in options:
                    options_formatted.append(f"{len(options_formatted)+1}. {str(item).capitalize()}")

                interface.display_option_menu(options_formatted, str(settings_category).capitalize())

                try:
                    actual_option = get_option(len(options), "Choose the option")

                    if actual_option <= len(options) and actual_option > 0:
                        option.append(options[actual_option-1])
                    else:
                        raise ValueError
                except ValueError:
                    option = []
                    interface.display_message(Messages.INVALID.value)
                    break

            if len(option) == 0:
                return name, None
            else:
                return name, option

    while True:
        space()
        interface.display_option_menu(['1. Players', '2. Pokemons', '3. Moves', '4. Items', '5. Exit'], "Settings")

        try:
            option = get_option(5)
        except ValueError:
            interface.display_message(Messages.INVALID.value)
            continue

        if option == 5:
            break

        space()
        interface.display_option_menu(['1. View', '2. Edit', '3. Create', '4. Exit'])

        try:
            sub_option = get_option(4)

            if sub_option == 4:
                continue
        except ValueError:
            interface.display_message(Messages.INVALID.value)
            continue

        type_list = ['nature', 'dark', 'fairy', 'rock', 'fire', 'water', 'psychic', 'fighter', 'normal']

        space()
        match option:
            case 1: # Players
                pass
            case 2: # Pokemons
                pass
            case 3: # Moves
                name, options = some(sub_option, "moves", [['attacks', 'defenses', 'healings', 'powers'], type_list])
                if options is not None:
                    damage = get_option(0, "Damage")
                    sp = get_option(0, "Sp")

                    move_data = {
                        'category': options[0],
                        'name': name,
                        'type': options[1],
                        'damage': damage,
                        'effect': None,
                        'sp': sp
                    }

                    storage.generate_move_data(move_data)
            case 4: # Items
                pass
            case _: # Else
                interface.display_message(Messages.INVALID.value)
                continue
# just space
def space():
    print("\n"*40)

interface = Interface()
storage = Storage()
player = Player()
pokemon = Pokemon()

storage.create_folders()

while True:
    space()
    interface.display_option_menu(['1. Play', '2. Versus', '3. Settings', '4. Exit'])
    print()

    try:
        option = get_option(4)
    except ValueError:
        interface.display_message(Messages.INVALID.value)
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
            interface.display_message(Messages.INVALID.value)
    
