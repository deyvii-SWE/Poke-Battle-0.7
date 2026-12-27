
from src.Utils import (
    space,
    get_option,
)

from src.Game import (
    play_game,
    versus,
)

from src.Interface import Interface
from src.Storage import Storage
from src.Player import Player
from src.Pokemon import Pokemon
from src.enums.ExceptionsMessage import Messages

def settings(storage, interface): # to edit or create all things
    def capture_infos(sub_option, settings_category, options_list, allow_none_type = False):
        if sub_option == 1: # view
            storage.get_datas_in_folder(f"{settings_category}")
        else: # Create and edit
            interface.display_head_interface()
            print()
            # here we get the name
            name = str(input(" +- Name: "))
            print()

            if name == "":
                if allow_none_type:
                    name = None
                else:
                    raise ValueError

            # select option logic works with multy options list
            option = []
            for options in options_list:
                # formated list
                options_formatted = []

                # formats item by item into this format "0. ItemName"
                for item in options:
                    options_formatted.append(f"{len(options_formatted)+1}. {str(item).capitalize()}")

                # display the options
                interface.display_option_menu(options_formatted, str(settings_category).capitalize())

                try:
                    # gets the actual option
                    actual_option = get_option(max_option=len(options), text="Choose the option", allow_none_type=allow_none_type)
                except ValueError:
                    interface.display_message(Messages.INVALID.value)
                    continue

                if actual_option is not None:
                    actual_option = int(actual_option)
                    if actual_option <= len(options) and actual_option > 0:
                        option.append(options[actual_option-1])
                    else:
                        raise ValueError
                    
            if len(option) == 0:
                return name, None
            else:
                return name, option

    while True:
        space()
        interface.display_option_menu(['1. Players', '2. Exit'], "Settings")

        try:
            option = get_option(min_option=1)
        except ValueError:
            interface.display_message(Messages.INVALID.value)
            continue

        if option == 2:
            break

        space()

        if option == 1:
            interface.display_option_menu(['1. View', '2. Create', '3. Exit'], "Settings")
        else:
            interface.display_option_menu(['1. View', '2. Edit', '3. Create', '4. Exit'], "Settings")

        try:
            sub_option = get_option(max_option=3 if option == 1 else 4, min_option=1)

            if sub_option == 4: # exit
                continue
            
        except ValueError:
            interface.display_message(Messages.INVALID.value)
            continue

        # sets the first pokemon list
        first_pokemon = ['Charmander', 'Bulbasaur', 'Squirtle', 'Pikachu']

        space()
        match option:
            case 1: # Players
                if sub_option == 2: # create
                    try:
                        # gets the name and the first pokemon
                        name, options = capture_infos(sub_option, "player", [first_pokemon])
                        if name is None:
                            raise ValueError
                    except ValueError:
                        interface.display_message(Messages.INVALID.value)
                        continue # go back to the start of the loop

                    if options is not None:
                        player_pokemon = options[0]
                        player_pokemon = storage.get_pokemon_data(player_pokemon)

                        if player_pokemon is None:
                            interface.display_message(Messages.EMPTY_POKEMON.value)
                            continue

                    player = Player(name)
                    player.add_pokemon(player_pokemon)

                    # save the player data
                    storage.generate_player_data(player)
                elif sub_option == 1: # view (add delete here, we dont want to edit the player manually)
                    # get all player datas
                    player_datas = storage.get_datas_in_folder(f"player")

                    # filter them and get just the name
                    for data in player_datas:
                        player_datas[player_datas.index(data)] = data.stem

                    # set the actual page and get separetes the move page by 10 items
                    actual_page = 0
                    player_pages= list(player_datas[i:i+10] for i in range(0, len(player_datas), 10))
                    while True: # loop for the page interface (True for visible only)
                        space()
                        interface.display_page_interface(actual_page, len(player_pages)-1, player_pages[actual_page] if len(player_pages) > 0 else "", True, True)
                        page_option = str(input(" +- Option: ")).strip().lower()
                        
                        match page_option:
                            case "next": # next page
                                if actual_page < len(player_pages)-1:
                                    actual_page += 1
                                else:
                                    interface.display_message(Messages.INVALID_PAGE.value)
                            case "prev": # previous page
                                if actual_page > 0:
                                    actual_page -= 1
                                else:
                                    interface.display_message(Messages.INVALID_PAGE.value)
                            case "d":
                                try:
                                    # get the index
                                    index = get_option(max_option=len(player_pages[actual_page]), text="player number")

                                    # verify if the index is valid
                                    if index > len(player_pages[actual_page]) - 1:
                                        raise ValueError
                                    
                                except ValueError:
                                    interface.display_message(Messages.INVALID.value)
                                    continue 

                                # get the full data and delete
                                player_data = storage.get_player_data(player_pages[actual_page][index])
                                storage.delete_player_data(player_data['name'])

                                space()
                                interface.display_message(Messages.FILE_DELETED.value)
                                break
                            case "x": # exit
                                break
                            case _: # else
                                interface.display_message(Messages.INVALID.value)
            case _: # Else
                interface.display_message(Messages.INVALID.value)
                continue

def main():
    interface = Interface()
    storage = Storage()
    player = Player()
    pokemon = Pokemon()

    storage.create_folders()

    while True:
        space()
        interface.display_option_menu(['1. Play', '2. Versus', '3. Settings', '4. Exit'])

        try:
            option = get_option(max_option=4)
        except ValueError:
            interface.display_message(Messages.INVALID.value)
            continue

        if option == 4:
            break

        match option: 
            case 1: # play
                play_game(player, storage, interface)
            case 2: # versus
                versus(player, storage, interface)
            case 3: # settings
                settings(storage, interface)
            case _: # else
                interface.display_message(Messages.INVALID.value)

if __name__ == '__main__':
    main()