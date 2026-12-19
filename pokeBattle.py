
from src.Interface import Interface
from src.Storage import Storage
from src.Player import Player
from src.Pokemon import Pokemon
from src.enums.ExceptionsMessage import Messages

from pathlib import Path
from random import choice, randint, sample

import copy

# In the distance three towers shines. They are calling you, from the deep darkness, from the highest in the heaven and from far away in the horizons
# ["1. Let me be consumed by the darkness", "2. I want to walk through the heavens", "3. Behind the sun are hidden my secrets"]

def get_random_pokemon_datas():
        # get all pokemons
        pokemon_datas = storage.get_datas_in_folder("pokemons")

        # filter to get the names only
        pokemon_names = [data['name'] for data in pokemon_datas]

        while True:
            temp_list = sample(pokemon_names, 3)

            for name in temp_list:
                data = storage.get_pokemon_data(name)

                if data['rarity'] == 'Divinity' or data['rarity'] == 'Boss':
                    continue

            break

        # main list
        pokemons = []
        # temporary

        # empty list
        pokemons = []
        for pokemon in temp_list:
            pokemon_data = storage.get_pokemon_data(pokemon)

            # append the pokemon to the list
            pokemons.append(pokemon_data)

        # in case if the except trigger
        if len(pokemons) < 3:
            raise FileNotFoundError

        # return it
        return pokemons

def get_option(max_option = 2, text = "Option", allow_none_type = False):
    option = str(input(f" +- {text}: "))

    if option is not None and option != '':
        if int(option) < 0:
            raise ValueError

    if not allow_none_type:
        if option is None or option == "" or int(option) > max_option and max_option != 0:
            raise ValueError

    if option is not None and option != "":
        return option
    elif allow_none_type:
        return None
    else:
        raise ValueError

def battle(bot_pokemons, player, versus_mode = False):
    def apply_damage(attacker, oponent, attack):
        # effective list
        effective = {
            "fire": "nature",
            "nature": "eletric",
            "electric": "water",
            "water": "rock",
            "rock": "fire",
            "dark": "psychic",
            "fighter": "dark"
        }

        # show info that the effect will be applied
        if attack['effect'] is not None and attack not in oponent.effects:
            interface.display_message(f"{attacker.name} applies {attack['effect']} in {oponent.name}")
            oponent.effects.append(copy.deepcopy(attack))

        # if the attack is from the same type as the pokemon add +5 to the damage
        damage = attack['damage']
        if attack['type'] == attacker.type:
            damage += 5

        if effective.get(attack['type']) == oponent.type:
            interface.display_message(f"{attack['name']} it's super effective!!")
            damage += 10
        elif effective.get(oponent.type) == attack['type']:
            interface.display_message(f"{attack['name']} it's not Very Effective.")
            damage -= 10

        if randint(0, 11) <= attacker.get_attack():
            damage = damage * 2
            interface.display_message(f"{attacker.name} landed a critical!!!")

        attaker_effects = [attacks['effect'] for attacks in attacker.effects]
        oponent_effects = [attacks['effect'] for attacks in oponent.effects]

        # damage
        # confuse effect
        if 'confuse' in attaker_effects:
            if randint(0, 100) == 30:
                interface.display_message(f"{attacker.name} are confuse! He attacked himself!")
                attacker.take_damage(damage)
                return
        else:
            if 'evasion_up' in oponent_effects:
                if randint(0, 100) == 35+(oponent.speed + oponent.extra_spd):
                    interface.display_message(f"{oponent.name} rise his focus and evade the attack!")
                    return
                
            if 'defense_up' in oponent_effects:
                if randint(0, 100) == 35+(oponent.defense + oponent.extra_def):
                    interface.display_message(f"{oponent.name} blocked the attack!")
                    return
                
            if 'reflect' in oponent_effects:
                interface.display_message(f"{oponent.name} skins are like thorns! You feel it back")
                oponent.take_damage((damage / 2) - oponent.defense)
                attacker.take_damage((damage / 2) - attacker.defense)
                return

            if 'damage_reduction' in oponent_effects:
                interface.display_message(f"{oponent.name} rise his element! The damage is reduced!")
                oponent.take_damage(damage - (5 + oponent.defense))
                return

            if 'damage_reduction' in oponent_effects:
                interface.display_message(f"{oponent.name} rise his element! The damage is reduced!")
                oponent.take_damage(damage - (5 + oponent.defense))
                return
            else: # normal attack
                oponent.take_damage(damage - oponent.defense)
                return

    def pokemon_defeated(pokemon, pokemons_list, actual, opponent = False):
        if not pokemon.stats:
            space()
            interface.display_message(f"!!! {pokemon.name} has been defeated. !!!")

            pokemons_list[actual] = pokemon.get_data()

            # verify if have more pokemons
            for next_pokemon in pokemons_list:

                if next_pokemon['stats']:
                    # get next pokemon
                    actual = pokemons_list.index(next_pokemon)
                    pokemon.load_infos(pokemons_list[actual])
                    pokemon.loaded_moves = []

                    for move in pokemon.moves:
                        pokemon.load_move(storage.get_move_data(move))
            if all(not poke['stats'] for poke in pokemons_list): # if all pokemons has been defeated
                space()
                interface.display_message(f"!!! The {"player" if opponent else "opponent"} has been defeated !!!")

        return pokemon, pokemons_list, actual

    def pass_effect_duration(pokemon):
        # go through all the effects
        for effect in pokemon.effects:
            # effects working
            if effect['effect'] == 'burn':
                interface.display_message(f"{pokemon.name} is burning!!")
                pokemon.take_damage(5)
            elif effect['effect'] == 'poison':
                interface.display_message(f"{pokemon.name} is poisoned!!")
                pokemon.take_damage(3)
            elif effect['effect'] == 'heal':
                interface.display_message(f"{pokemon.name} is healing!!")
                pokemon.healing(5)

            # effect duration
            if effect['effect_duration'] <= 0:
                interface.display_message(f"{effect['name']} from {pokemon.name} ended!!")
                pokemon.effects.remove(effect)
            else:
                effect['effect_duration'] -= 1

    def allpokemons_isdefeated(pokemon_list):
        if all(poke['stats'] == False for poke in pokemon_list):
            return True
        return False

    # Set actual pokemon
    actual_bot_pokemon = 0
    actual_player_pokemon = 0

    # instance classes
    bot_pokemon = Pokemon()
    player_pokemon = Pokemon()

    # load infos
    bot_pokemon.load_infos(bot_pokemons[actual_bot_pokemon])
    player_pokemon.load_infos(player.pokemons[actual_player_pokemon])

    # load moves
    for move in player_pokemon.moves:
        move_loaded = storage.get_move_data(move)

        if move_loaded is not None:
            player_pokemon.load_move(move_loaded)

    for move in bot_pokemon.moves:
            move_loaded = storage.get_move_data(move)
    
            if move_loaded is not None:
                bot_pokemon.load_move(move_loaded)

    interface.display_message(f"{player_pokemon.name} speed: {player_pokemon.speed} VS {bot_pokemon.name} speed: {bot_pokemon.speed}")

    if bot_pokemon.speed > player_pokemon.speed:
        turn = False
    else:
        turn = True

    interface.display_message(f"{player_pokemon.name if player_pokemon.speed > bot_pokemon.speed else bot_pokemon.name} starts!")

    while True: # battle starts
        if not turn: # bot attack
            move_selected = choice(bot_pokemon.loaded_moves)

            space()
            interface.display_message(f"{bot_pokemon.name} used {move_selected['name']}!!!")

            # ARRANGE IT LATER
            # verify if the move type is normal and is from category attack, because this setting dont need sp
            if move_selected['type'] == 'normal' and move_selected['category'] == 'attacks':
                pass
            else: # else verify if the player have sp enough
                if bot_pokemon.actual_sp < (move_selected['sp'] * -1):
                    continue

            match move_selected['category']:
                case "attacks": # attacks
                    # every NORMAL attack regens sp
                    bot_pokemon.generate_sp(move_selected['sp'])

                    # damage
                    apply_damage(bot_pokemon, player_pokemon, move_selected)
                case "healings": # healings
                    bot_pokemon.generate_sp(move_selected['sp'])
                                                
                    interface.display_message(f"{bot_pokemon.name} used {move_selected['name']}!!")
                    interface.display_message(f"Effect: {move_selected['effect']}!!")
                                                
                    # verify it the hp is already on the max
                    if bot_pokemon.actual_hp < bot_pokemon.max_hp:
                        # warning
                        interface.display_message(f"{bot_pokemon.name} healed himself gaining +{move_selected['damage']} of HP!")
                        bot_pokemon.healing(move_selected['damage']) # heals
                    else:
                        interface.display_message(f"{bot_pokemon.name} is already full of HP!")

                case "powers":
                    bot_pokemon.generate_sp(move_selected['sp'])
                    
                    # verify if the move have effects
                    if move_selected['effect'] is not None:
                        # effect logic
                        if move_selected['effect'] == 'damage_reduction':
                            bot_pokemon.rise_extra_def(2)
                        elif move_selected['effect'] == 'defense_up':
                            bot_pokemon.rise_extra_def(4)
                        elif move_selected['effect'] == 'evasion_up':
                            bot_pokemon.rise_extra_spd(2)
                        elif move_selected['effect'] == 'speed_up':
                            bot_pokemon.rise_extra_spd(5)
                        elif move_selected['effects'] == 'attack_up':
                            bot_pokemon.rise_extra_atk(5) 

                        # warning
                        interface.display_message(f"Effect: {move_selected['effect']}!!")

                        # logic to dont hit himself
                        if move_selected['effect'] == 'confuse' or move_selected['effect'] == 'paralyze' or move_selected['effect'] == 'burn' or move_selected['effect'] == 'poison':
                            player_pokemon.effects.append(copy.deepcopy(move_selected))
                        else:
                            bot_pokemon.effects.append(copy.deepcopy(move_selected))

                case _: # else
                    interface.display_message(Messages.INVALID.value)
                    continue
        else:
            # verify if the pokemon index is right
            if actual_bot_pokemon > len(bot_pokemons) or actual_player_pokemon > len(player.pokemons):
                interface.display_message(Messages.MORE_POKEMONS_THEN_EXCPECTED.value)
                break

            # bot pokemon bars infos
            bot_pokemon_bars = [
                ("Health", bot_pokemon.max_hp, bot_pokemon.actual_hp),
                ("SP", bot_pokemon.max_sp, bot_pokemon.actual_sp)
            ]

            # player pokemon bars infos
            player_pokemon_bars = [
                ("Health", player_pokemon.max_hp, player_pokemon.actual_hp),
                ("SP", player_pokemon.max_sp, player_pokemon.actual_sp),
            ]

            space()
            # show battle interface
            interface.display_battle_interface(bot_pokemon_bars, bot_pokemon.name, player_pokemon_bars, player_pokemon.name)

            try:
                option = int(get_option(4))

                if option <= 0:
                    raise ValueError
            except ValueError:
                interface.display_message(Messages.INVALID.value)
                continue

            match option:
                case 1: # Moves
                    space()
                    interface.display_bars(player_pokemon_bars, player_pokemon.name)
                    interface.display_option_menu(list(f"{player_pokemon.loaded_moves.index(move)}. {move['name']} | DMG: {move['damage']}(+{"5" if player_pokemon.type == move['type'] and move['category'] == 'attacks' else "0"}) | SP: {"+" if move['category'] == 'attacks' and move['type'] == 'normal' else ""}{move['sp']}" for move in player_pokemon.loaded_moves), f"{player_pokemon.name} moves!", 12)


                    try:
                        option = int(get_option(len(player_pokemon.moves)))

                        if option < 0:
                            raise ValueError
                    except ValueError:
                        interface.display_message(Messages.INVALID.value)
                        continue

                    move_selected = player_pokemon.loaded_moves[option]

                    space()
                    interface.display_message(f"{player_pokemon.name} used {move_selected['name']}!!!")

                    # ARRANGE IT LATER
                    # verify if the move type is normal and is from category attack, because this setting dont need sp
                    if move_selected['type'] == 'normal' and move_selected['category'] == 'attacks':
                        pass
                    else: # else verify if the player have sp enough
                        if player_pokemon.actual_sp < (move_selected['sp'] * -1):
                            interface.display_message(f"{player_pokemon.name} SP is not enough!!!")
                            continue

                    match move_selected['category']:
                        case "attacks": # attacks
                            # every NORMAL attack regens sp
                            player_pokemon.generate_sp(move_selected['sp'])

                            space()
                            # damage
                            apply_damage(player_pokemon, bot_pokemon, move_selected)
                        case "healings": # healings
                            player_pokemon.generate_sp(move_selected['sp'])
                            
                            interface.display_message(f"{player_pokemon.name} used {move_selected['name']}!!")
                            interface.display_message(f"Effect: {move_selected['effect']}!!")
                            

                            # verify it the hp is already on the max
                            if player_pokemon.actual_hp < player_pokemon.max_hp:
                                # warning
                                interface.display_message(f"{player_pokemon.name} healed himself gaining +{move_selected['damage']} of HP!")
                                player_pokemon.healing(move_selected['damage']) # heals
                            else:
                                interface.display_message(f"{player_pokemon.name} is already full of HP!")
                        case "powers": # powers
                            player_pokemon.generate_sp(move_selected['sp'])

                            # verify if the move have effects
                            if move_selected['effect'] is not None:
                                # effect logic
                                if move_selected['effect'] == 'damage_reduction':
                                    player_pokemon.rise_extra_def(2)
                                elif move_selected['effect'] == 'defense_up':
                                    player_pokemon.rise_extra_def(4)
                                elif move_selected['effect'] == 'evasion_up':
                                    player_pokemon.rise_extra_spd(2)
                                elif move_selected['effect'] == 'speed_up':
                                    player_pokemon.rise_extra_spd(5)
                                elif move_selected['effect'] == 'attack_up':
                                    player_pokemon.rise_extra_atk(5)

                                # warning
                                interface.display_message(f"Effect: {move_selected['effect']}!!")

                                # logic to dont hit himself
                                if move_selected['effect'] == 'confuse' or move_selected['effect'] == 'paralyze' or move_selected['effect'] == 'burn' or move_selected['effect'] == 'poison':
                                    bot_pokemon.effects.append(copy.deepcopy(move_selected))
                                else:
                                    player_pokemon.effects.append(copy.deepcopy(move_selected))
                        case _: # else
                            interface.display_message(Messages.INVALID.value)
                            continue
                case 2: # Items
                    space()
                    interface.display_message("This option is unavaliable for now!!!")
                    continue
                case 3: # More
                    space()
                    interface.display_option_menu(["1. Change pokemon", f"2. Capture {"(locked)" if versus_mode else ""}", "3. Exit"])

                    try:
                        option = int(get_option(3))

                        if option <= 0:
                            raise ValueError
                    except ValueError:
                        space()
                        interface.display_message(Messages.INVALID.value)
                        continue

                    if option == 3:
                        continue

                    match option:
                        case 1: # change pokemon
                            space()
                            interface.display_option_menu((f"{i}. {player.pokemons[i]['name']} | stats: {player.pokemons[i]['stats']} | active: {"True" if player.pokemons[i]['name'] == player_pokemon.name else "False"}" for i in range(0, len(player.pokemons))))

                            try:
                                option = int(get_option(len(player.pokemons)-1))

                                if option < 0:
                                    raise ValueError
                            except ValueError:
                                space()
                                interface.display_message(Messages.INVALID.value)
                                continue

                            if player.pokemons[option]['stats']:
                                interface.display_message(f"{player_pokemon.name} was resplaced by {player.pokemons[option]['name']}")

                                actual_player_pokemon = option
                                player_pokemon.load_infos(player.pokemons[option])

                                for move in player.pokemons[option]['moves']:
                                    player_pokemon.load_move(storage.get_move_data(move))
                        case 1: # capture pokemon
                            if not versus_mode:
                                pass
                            else:
                                space()
                                interface.display_message("In versus mode you cant capture pokemons!!!")
                                continue
                        case _:
                            interface.display_message(Messages.INVALID.value)
                            continue
                case 4: # Run
                    space()
                    interface.display_message(f"{player_pokemon.name} are trying to escape!!!")

                    if randint(0, 11) <= player_pokemon.speed:
                        interface.display_message(f"{player_pokemon.name} was fast enough!!!")
                        return False
                    else:
                        interface.display_message(f"{player_pokemon.name} get caught!!!")
                case _: # else
                    interface.display_message(Messages.INVALID.value)
                    break
        
        if turn: # player to bot turn
            # speed blitz
            if not player_pokemon.try_speed_blitz(randint(0, 31), interface):
                # paralyze effect
                if not any(effect['effect'] == 'paralyze' for effect in bot_pokemon.effects):
                    turn = not turn
        else: # bot to player turn
            # speed blitz
            if not bot_pokemon.try_speed_blitz(randint(0, 31), interface):
                # paralyze effect
                if not any(effect['effect'] == 'paralyze' for effect in player_pokemon.effects):
                    turn = not turn

        pass_effect_duration(player_pokemon)
        pass_effect_duration(bot_pokemon)

        # verify defeated pokemons
        player_pokemon, player.pokemons, actual_player_pokemon = pokemon_defeated(player_pokemon, player.pokemons, actual_player_pokemon, True)
        bot_pokemon, bot_pokemons, actual_bot_pokemon = pokemon_defeated(bot_pokemon, bot_pokemons, actual_bot_pokemon)

        # if player wins
        if allpokemons_isdefeated(bot_pokemons):
            space()
            interface.display_message(f"{player.name} wins!!!")

            if player.increase_exp(randint(player.level * 10, player.level * 500)):
                space()
                interface.display_message(f"{player.name} IS LEVEL {player.level}!!!")

                if player.new_pokemon:
                    random_pokemons = get_random_pokemon_datas()

                    space()
                    interface.display_option_menu((f"{i}. {random_pokemons[i-1]['name']}" for i in range(len(random_pokemons))), "choose your pokemon!!!")

                    try:
                        option = int(get_option(2))

                        if option < 0:
                            raise ValueError
                    except ValueError:
                        interface.display_message(Messages.INVALID.value)
                        continue

                    player.pokemons.append(random_pokemons[option-1])

                    space()
                    interface.display_message(f"{random_pokemons[option-1]['name']} was selected!!!")

                    player.new_pokemon = False

            for pokemon in player.pokemons:
                if not pokemon["stats"]:
                    pokemon["stats"] = True

            return True

        if allpokemons_isdefeated(player.pokemons):
            space()
            interface.display_message(f"opponent wins!!!")

            for pokemon in player.pokemons:
                if not pokemon["stats"]:
                    pokemon["stats"] = True

            return False # here we gonna just end

# options
def play_game():
    interface.display_message("This mode isnt avaliable yet!!!")

def versus():
    while True: # Versus mode
        if not player.isloaded(): # load profile
            space()
            # warning
            interface.display_message("This mode requires a player profile. If you haven't created one yet, we recommend playing the Main Mode first to collect more Pokémon. You can still enter Versus Mode with just one Pokémon, but be warned: the battles will be much more challenging!")

            space()
            interface.display_option_menu(['1. Load player', '2. Exit'], "You need a player profile!")

            try:
                option = int(get_option(2))

                if option <= 0:
                    raise ValueError
            except ValueError:
                interface.display_message(Messages.INVALID.value)
                continue

            if option == 2: # exit
                break

            match option:
                case 1: # load
                    # get all player datas
                    player_datas = storage.get_datas_in_folder(f"player")

                    # filter them and get just the name
                    for data in player_datas:
                        player_datas[player_datas.index(data)] = str(data).split("\\")[-1]

                    actual_page = 0
                    player_pages = list(player_datas[i:i+10] for i in range(0, len(player_datas), 10))

                    while True: # loop for the page interface (True for visible only)
                        space()
                        interface.display_page_interface(actual_page, len(player_pages)-1, player_pages[actual_page] if len(player_pages) > 0 else "")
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
                            case "s":
                                try:
                                    # get the index
                                    index = int(get_option(len(player_pages[actual_page]), "player number"))

                                    # verify if the index is valid
                                    if index > len(player_pages[actual_page]) - 1:
                                        raise ValueError
                                    
                                except ValueError:
                                    interface.display_message(Messages.INVALID.value)
                                    continue 

                                # get the full data and load
                                player_data = storage.get_player_data(player_pages[actual_page][index])
                                player.load_player(player_data)
                                break
                            case "x": # exit
                                break
                            case _: # else
                                interface.display_message(Messages.INVAL.value)
                case _: # else
                    interface.display_message(Messages.INVALID.value)
                    continue

        space()
        # welcome message
        interface.display_message("Welcome to Versus Mode! Use your main player to battle against the bot. Your consecutive victories will be recorded, so give it your best shot!")

        consecutive_wins = 0
        while True:
            try:
                # get 3 random pokemons (not repeated)
                bot_pokemons = get_random_pokemon_datas()
            except: # exception mainly for FileNotFoundError
                interface.display_message(Messages.EXCEPTION.value)
                break

            storage.edit_player_data(player.name, player.level, player.exp, player.pokemons, player.runs, player.arcade)

            if battle(bot_pokemons, player, True):
                consecutive_wins += 1

                if player.arcade < consecutive_wins:
                    player.arcade = consecutive_wins
                    storage.edit_player_data(player.name, player.level, player.exp, player.pokemons, player.runs, player.arcade)
            else:
                storage.edit_player_data(player.name, player.level, player.exp, player.pokemons, player.runs, player.arcade)
                break
        break
        
def settings(): # to edit or create all things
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
                    actual_option = get_option(len(options), "Choose the option", allow_none_type)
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
            # main option to see where we gonna do
            option = int(get_option(2))

            if option == 0:
                raise ValueError
            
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
            # sub option to decide what we gonna do
            sub_option = int(get_option(3 if option == 1 else 4))

            if sub_option == 4: # exit
                continue

            if sub_option <= 0: # invalid option
                raise ValueError
            
        except ValueError:
            interface.display_message(Messages.INVALID.value)
            continue

        # sets the type list
        type_list = ['nature', 'dark', 'fairy', 'rock', 'fire', 'water', 'psychic', 'fighter', 'eletric', 'normal']
        # sets the first pokemon list
        first_pokemon = ['Charmander', 'Bumbasaur', 'Squirtle', 'Pikachu']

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

                    # sets the player data
                    player_data = {
                        'name': name,
                        'level': 0,
                        'exp': 0,
                        'pokemons': [player_pokemon], # here we sets the pokemon data
                        'runs': 0,
                        'arcade': 0
                    }

                    # save the player data
                    storage.generate_player_data(player_data)
                elif sub_option == 1: # view (add delete here, we dont want to edit the player manually)
                    # get all player datas
                    player_datas = storage.get_datas_in_folder(f"player")

                    # filter them and get just the name
                    for data in player_datas:
                        player_datas[player_datas.index(data)] = str(data).split("\\")[-1]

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
                                    index = int(get_option(len(player_pages[actual_page]), "player number"))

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
                                interface.display_message(Messages.INVAL.value)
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
        option = int(get_option(4))
    except ValueError:
        interface.display_message(Messages.INVALID.value)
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

# the versus mode is working well now, just need to test the battle one more time, and take a
# deep look into the effects, thats improtant.

# next step, we need to create the dialogs now, maybe we gonna do it adding a file with the dialogs
# for a translate its better for now

# main play logic

# The player will choose between 4 paths
# 
# THE 4 PATHS:
#
# 1. Time
# 2. Darkness
# 3. Space
# 4. Knowledge
#
# Every 10 levels a boss from the path type will appears, the player will can capture this pokemon
# with the pokeballs that you found on the way, or just defeat it, the path will have 30 levels in the total
# in the last level the main boss will appears the bosses will be:
#
# 1. FOR TIME:  Celebi (Frist), Absol (Second), Dialga (Main) 
# 2. FOR DARKNESS:  Yveltal (First),  Darkrai (Second), Giratina (Main)
# 3. FOR SPACE: Deoxys (First), Necrozma (Second), Palkia (Main)
# 4. FOR KNOWLEDGE: Metagross (First), Uxie (Second), Arceus (Main)
#
# The chances of capture will scale with the level, here the chances
#
# Normal: 35% (Scale with the pokeball type)
# Elites: 30% (Scale with the pokeball type)
# Mini Bosses 25% (Scale with the pokeball type)
# Boss 1: 20% debuff: pokemon attack (Scale with the pokeball type)
# Boss 2: 15% debuff: pokemon speed (Scale with the pokeball Type)
# Boss 3: 10% debuff: pokemon defense (Scale with the pokeball type)
#
# Rare pokemons chances of appears for now will be this ones
#
# Mew: 5%
# Rayquaza: 2%