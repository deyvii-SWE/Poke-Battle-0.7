from pathlib import Path

from src.Utils import (
    space,
    get_option,
    format_player_items,
    get_random_pokemon_datas
)

from src.Battle import battle

from random import choice, sample, randint

from src.enums.ExceptionsMessage import Messages

import json

def play_game(player, storage, interface):
    while True: # Main loop
        if not player.isloaded(): # if player is not loaded load a player
            space()
            # warning
            interface.display_message("This mode requires a player profile. If you havent created yet, go to settings, select player and create one!")

            space()
            interface.display_option_menu(['1. Load player', '2. Exit'], "You need a player profile!")

            try:
                option = get_option(min_option=1)
            except ValueError:
                interface.display_message(Messages.INVALID.value)
                continue

            if option == 2: # exit
                break

            match option:
                case 1: # load
                    if not load_player_profile(player, storage, interface):
                        break
                case _: # else
                    interface.display_message(Messages.INVALID.value)
                    continue

        space()
        interface.display_message("One more time... Its just what i need...", "you")

        space()
        interface.display_message("One more time you stand along of the paths.. They are waiting for you...", "Narrator")

        # path list
        paths = ['exit', 'time', 'darkness', 'space', 'knowledge']

        # path list option
        space()
        interface.display_option_menu(list(f"{paths.index(path)+1}. {path.capitalize()} {"| BLOCKED" if player.runs+1 < paths.index(path) and path != 'exit' else ""}" for path in paths), "Choose your path")

        try: # get options
            option = get_option(max_option=min(player.runs+2, len(paths)))

            if option == 1: # exit
                player.unload_player()
                break
            
        except ValueError: # if error go back to the start
            interface.display_message(Messages.INVALID.value)
            continue

        # get the path name
        path_selected = paths[option-1]

        # set the dialogues variable
        dialogues = None
        
        dialogues_path = (
            Path(__file__).resolve().parent
            / "data"
            / "dialogues"
            / "en.json"
        )


        # load all dialogues
        try:
            with open(dialogues_path, "r", encoding="utf-8") as file:
                dialogues = json.load(file) # loads the raw dialogues

            # get the messages from the path selected
            dialogues = dialogues[path_selected]
        except Exception as e: # Error with the dialogue file
            space()
            interface.display_message(Messages.FILE_NOT_FOUND.value)
            continue

        if len(dialogues) <= 0:
            space()
            interface.display_message(Messages.CHAPTER_NOT_AVALIABLE.value)
            continue

        player.delete_all_items()

        # add the initial items
        player.add_item("pokeball", 5)
        player.add_item("revive", 1)
        player.add_item("med_hp_potion", 3)
        player.add_item("sp_berry", 3)

        item_list = format_player_items(player.items)

        space()
        interface.display_option_menu(item_list, "Initial items!")
        input("...")

        # set level
        level = 1
        while level <= 31: # loop
            space()
            interface.display_message(f"STAGE: {level}!")

            player.delete_all_pokemons_inBattle()


            try:
                # get the messages by the level
                messages = dialogues[str(level)]
            except KeyError:
                messages = []

            # this is to print all the messages
            for message in messages:
                interface.display_message(message['text'], message['speaker'])

            if level == 31:

                space()
                interface.display_message(f"{path_selected} finished...")

                match path_selected:
                    case "time":
                        player.set_runs(1)
                    case "darkness":
                        player.set_runs(2)
                    case "space":
                        player.set_runs(3)
                    case "knowledge":
                        player.set_runs(4)

                storage.edit_player_data(player)
                break

            # set bot_pokemon variables
            match level:
                case 10:
                    if path_selected == 'time':
                        bot_pokemons = [storage.get_pokemon_data('Celebi')]
                case 20:
                    if path_selected == 'time':
                        bot_pokemons = [storage.get_pokemon_data('Absol')]
                case 30:
                    if path_selected == 'time':
                        bot_pokemons = [storage.get_pokemon_data('Dialga')]
                case _:
                    bot_pokemons = get_random_pokemon_datas(storage, randint(1, 3))

            special_stages = [10, 20, 30]

            # start battle
            if level not in special_stages:
                base_stage_value = randint(0, 100) # base chance for stage
            else:
                base_stage_value = 70

            if base_stage_value > 0 and base_stage_value <= 80: # Battle
                if battle(bot_pokemons, player, storage, interface): # exp multiplied by 2
                    storage.edit_player_data(player)
                else:
                    storage.edit_player_data(player)
                    break
            elif base_stage_value > 80 and base_stage_value <= 95: #  Chest room
                space()
                interface.display_message("Walking through this lands where screams means that you are safe... Something different takes your attention..", "Narrator")
                interface.display_message("A Small wooden chest.. That still have blood on the keys...", "Narrator")

                # get all items from data set
                all_items = storage.get_datas_in_folder("items")[0]

                # sort and get 3 of those items
                loot_chest = sorted(all_items)
                loot_chest = sample(loot_chest, 3)

                interface.display_option_menu((loot for loot in loot_chest), "Chest content...", 10)
                input("...")

                # loop to see if the player got the item
                for loot in loot_chest:
                    player.add_item(loot, randint(1, 3))
            elif base_stage_value > 95 and base_stage_value <= 100: # Special ecounter
                special_pokemons = ['Mew', 'Rayquaza']

                space()
                interface.display_message("The earth hear your soul, and something special looks at you...", "Narrator")

                # clear the bot pokemons list and add the special encounter
                bot_pokemons.clear()
                bot_pokemons.append(storage.get_pokemon_data(choice(special_pokemons)))

                if battle(bot_pokemons, player, storage, interface): # exp multiplied by 4
                    storage.edit_player_data(player)
                else:
                    break

            # increase level
            level += 1

            space()

def versus(player, storage, interface):
    while True: # Versus mode
        if not player.isloaded(): # load profile
            space()
            interface.display_message("This mode requires a player profile. If you haven't created one yet, we recommend playing the Main Mode first to collect more Pokémon. You can still enter Versus Mode with just one Pokémon, but be warned: the battles will be much more challenging!")

            space()
            interface.display_option_menu(['1. Load player', '2. Exit'], "You need a player profile!")

            try:
                option = get_option(min_option=1)
            except ValueError:
                interface.display_message(Messages.INVALID.value)
                continue

            if option == 2: # exit
                break

            match option:
                case 1: # load
                    if not load_player_profile(player, storage, interface):
                        break
                case _: # else
                    interface.display_message(Messages.INVALID.value)
                    continue

        player.delete_all_pokemons_inBattle()

        space()
        # welcome message
        interface.display_message("Welcome to Versus Mode! Use your main player to battle against the bot. Your consecutive victories will be recorded, so give it your best shot!")

        consecutive_wins = 0
        while True:
            try:
                # get 3 random pokemons (not repeated)
                bot_pokemons = get_random_pokemon_datas(storage)
            except FileNotFoundError:
                interface.display_message(Messages.FILE_NOT_FOUND.value)
                break

            storage.edit_player_data(player)

            if battle(bot_pokemons, player, storage, interface, True):
                consecutive_wins += 1

                if player.arcade < consecutive_wins:
                    player.arcade = consecutive_wins
                    storage.edit_player_data(player)
            else:
                storage.edit_player_data(player)
                player.unload_player()
                break
        break

def load_player_profile(player, storage, interface):
    # Get all player datas
    player_datas = storage.get_datas_in_folder(f"player")

    # Get only the profile names
    player_datas = [
        data.stem
        for data in player_datas
    ]

    player_pages = [
        player_datas[i:i+10]
        for i in range(0, len(player_datas), 10)
    ]

    actual_page = 0

    while True: # loop for the page interface (True for visible only)
        space()

        interface.display_page_interface(
            actual_page,
            len(player_pages)-1,
            player_pages[actual_page] if player_pages else ""
        )

        page_option = str(input(" +- Option: ")).strip().lower()
                        
        match page_option:
            case "next": # next page
                if actual_page < len(player_pages) - 1:
                    actual_page += 1
                else:
                    interface.display_message(Messages.INVALID_PAGE.value)

            case "prev": # previous page
                if actual_page > 0:
                    actual_page -= 1
                else:
                    interface.display_message(Messages.INVALID_PAGE.value)
                    
            case "s":
                try:
                    # get the index
                    index = int(
                        get_option(
                            max_option=len(player_pages[actual_page]) - 1,
                            text="player number"
                        )
                    )
                                    
                except (ValueError, IndexError):
                    space()
                    interface.display_message(Messages.INVALID.value)
                    continue 

                player_data = storage.get_player_data(
                    player_pages[actual_page][index]
                )
                
                player.load_player(player_data)
                return True
            case "x": # exit
                return False
            
            case _: # else
                interface.display_message(Messages.INVALID.value)



