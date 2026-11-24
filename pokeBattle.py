from src.Interface import Interface
from src.Storage import Storage
from src.Player import Player
from src.Pokemon import Pokemon
from src.enums.Messages import Messages

# In the distance three towers shines. They are calling you, from the deep darkness, from the highest in the heaven and from far away in the horizons
# ["1. Let me be consumed by the darkness", "2. I want to walk through the heavens", "3. Behind the sun are hidden my secrets"]

# get option function
def get_option(max_option = 2, text = "Option"):
    try:
        option = int(input(f" +- {text}: "))

        if option < 0:
            raise ValueError

        if option is not None and option > max_option and max_option != 0:
            raise ValueError
        return option
    except:
        interface.display_message(Messages.INVALID.value)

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
        interface.display_option_menu(['1. View', '2. Edit', '3. Create', '4. Exit'], "Settings")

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
                if sub_option == 3:
                    name, options = some(sub_option, "pokemons", [type_list])
                    if options is not None:
                        hp = get_option(0, "Max HP")
                        sp = get_option(0, "Max SP")

                        interface.display_option_menu(['1. Male', '2. Female'], "Sex")
                        sex = "male" if get_option(2, "Option") == 1 else "female"

                        interface.display_option_menu(['1. Yes', '2. No'], "Add evolution?")

                        # add evolution logic
                        if get_option(2, "Option") == 1:
                            pass

                        moves = []
                        actual_page = 0
                        while True:
                            categorys = ['attacks', 'defenses', 'healings', 'powers']
                            interface.display_option_menu(['1. Attacks', '2. Defenses', '3. Healings', '4. Powers', '5. Continue', '6. Cancel'], 'Add moves')
                            category_idx = get_option(6)

                            if category_idx == 5:
                                break

                            if category_idx == 6:
                                return

                            category = categorys[category_idx-1]

                            # add moves
                            move_datas = storage.get_datas_in_folder(f"moves/{category}")
                            move_datas = list(str(data).split("\\")[-1] for data in move_datas)
                            move_pages = list(move_datas[i:i+10] for i in range(0, len(move_datas), 10))

                            if len(move_datas) > 0:
                                while True:
                                    space()
                                    interface.display_page_interface(actual_page, len(move_pages)-1, move_pages[actual_page])
                                    page_option = str(input(" +- Option: ")).strip().lower()

                                    match page_option:
                                        case "next": # next page
                                            if actual_page < len(move_pages)-1:
                                                actual_page += 1
                                            else:
                                                interface.display_message(Messages.INVALID_PAGE.value)
                                        case "prev": # previous page
                                            if actual_page > 0:
                                                actual_page -= 1
                                            else:
                                                interface.display_message(Messages.INVALID_PAGE.value)
                                        case "s": # select
                                            # gets the index, the max option its the lenght of the actual page
                                            index = get_option(len(move_pages[actual_page]), "Attack number")
                                            # gets the move by the actual page and the index of the move in the actual page
                                            move_selected = storage.get_move_data(move_pages[actual_page][index])
                                            # append to the list
                                            moves.append(move_selected)
                                            break
                                        case "x": # exit
                                            break
                                        case _: # else
                                            pass
                            else:
                                interface.display_message(Messages.EMPTY_FOLDER.value)

                        pokemon_data = {
                                 'hp': hp,
                                 'sp': sp,
                                 'stats': True,
                                 'name': name,
                                 'type': options[0],
                                 'sex': sex,
                                 'evolution': None,
                                 'moves': moves
                        }

                        storage.generate_pokemon_data(pokemon_data)
                elif sub_option == 2:
                    pass
                elif sub_option == 1:
                    pokemon_datas = storage.get_datas_in_folder("pokemons")

                    for data in pokemon_datas:
                        if ".json" not in str(data):
                            pokemon_datas.remove(data)

                    for data in pokemon_datas:
                        idx = pokemon_datas.index(data)
                        pokemon_datas[idx] = str(data).split("\\")[-1]

                    actual_page = 0
                    pokemon_pages = list(pokemon_datas[i:i+10] for i in range(0, len(pokemon_datas), 10))
                    while True:
                        space()
                        interface.display_page_interface(actual_page, len(pokemon_pages)-1, pokemon_pages[actual_page], True)
                        page_option = str(input(" +- Option: ")).strip().lower()
                        
                        match page_option:
                            case "next": # next page
                                if actual_page < len(move_pages)-1:
                                    actual_page += 1
                                else:
                                    interface.display_message(Messages.INVALID_PAGE.value)
                            case "prev": # previous page
                                if actual_page > 0:
                                    actual_page -= 1
                                else:
                                    interface.display_message(Messages.INVALID_PAGE.value)
                            case "s": # select
                                # gets the index, the max option its the lenght of the actual page
                                index = get_option(len(move_pages[actual_page]), "Attack number")
                                # gets the move by the actual page and the index of the move in the actual page
                                move_selected = storage.get_move_data(move_pages[actual_page][index])
                                # append to the list
                                moves.append(move_selected)
                                break
                            case "x": # exit
                                break
                            case _: # else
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
    
