from random import choice, randint

from src.Pokemon import Pokemon
from src.Utils import space, get_option, format_player_items, get_player_item, get_random_pokemon_datas
from src.enums.ExceptionsMessage import Messages

import copy

def apply_damage(attacker, oponent, attack, interface):
    # effective list
    effective = {
        "fire": ["nature", "steel"],
        "nature": ["electric"],
        "electric": ["water"],
        "water": ["rock"],
        "rock": ["fire"],
        "dark": ["psychic"],
        "fighter": ["dark", "steel"],
        "dragon": ["dragon"],
        "steel": ["rock"],
        "flying": ["fighter", "nature"]
    }

    # show info that the effect will be applied
    if attack['effect'] is not None and attack not in oponent.effects:
        interface.display_message(f"{attacker.name} applies {attack['effect']} in {oponent.name}")
        oponent.effects.append(copy.deepcopy(attack))

    # if the attack is from the same type as the pokemon add +5 to the damage
    damage = attack['damage']
    if attack['type'] == attacker.type:
        damage += 5

    # if the attack type is effective against the oponent type
    if oponent.type in effective.get(attack['type'], []):
        interface.display_message(f"{attack['name']} it's super effective!!")
        damage += 10
    elif attack['type'] in effective.get(oponent.type, []): # else
        interface.display_message(f"{attack['name']} it's not Very Effective.")
        damage -= 10

    if randint(0, 31) <= attacker.get_attack(): # critical 
        damage = damage * 2
        interface.display_message(f"{attacker.name} landed a critical!!!")

    attacker_effects = [attacks['effect'] for attacks in attacker.effects]
    oponent_effects = [attacks['effect'] for attacks in oponent.effects]

    # damage
    # confuse effect
    if 'confuse' in attacker_effects:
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
        else: # normal attack
            oponent.take_damage(damage - oponent.defense)
            return

def pokemon_defeated(pokemon, pokemons_list, actual, storage, interface, opponent = False):
        if not pokemon.stats: # if status is False
            space()
            interface.display_message(
                f"!!! {pokemon.name} has been defeated. !!!"
            )

            pokemons_list[actual].update(pokemon.get_data_with_actual())

            # verify if have more pokemons
            for index, next_pokemon in enumerate(pokemons_list):
                if next_pokemon['stats']: # if status is True
                    # get next pokemon
                    actual = index

                    pokemon.loaded_moves = []

                    load_pokemon(
                        pokemon,
                        pokemons_list[index],
                        storage
                    )

                    break # break if a alive pokemon has found

            if all(poke['stats'] is False for poke in pokemons_list): # if all pokemons has been defeated
                space()
                interface.display_message(
                    f"!!! The {"player" if opponent else "opponent"} has been defeated !!!"
                )

        return pokemon, pokemons_list, actual

def pass_effect_duration(pokemon, interface):
    # go through all the effects
    for effect in pokemon.effects.copy():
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

def apply_power_effect(pokemon, opponent, move, interface):
    effect = move['effect']

    if effect is None:
        return

    # apply stats boost
    if effect == 'damage_reduction':
        pokemon.rise_extra_def(2)
    elif effect == 'defense_up':
        pokemon.rise_extra_def(4)
    elif effect == 'evasion_up':
        pokemon.rise_extra_spd(2)
    elif effect == 'speed_up':
        pokemon.rise_extra_spd(5)
    elif effect == 'attack_up':
        pokemon.rise_extra_atk(5) 
    
    interface.display_message(f"Effect: {effect}!!")

    # Negative effect are apllied to the opponent
    if effect in ('confuse', 'paralyze', 'burn', 'poison'):
        opponent.effects.append(copy.deepcopy(move))
    else:
        pokemon.effects.append(copy.deepcopy(move))

def execute_move(attacker, defender, move, interface):
    # Regenerate or spend SP
    attacker.generate_sp(move['sp'])

    match move['category']:
        case 'attacks':
            apply_damage(
                attacker,
                defender,
                move,
                interface
            )

        case 'healings':
            interface.display_message(
                f"Effect: {move['effect']}!!"
            )

            if attacker.actual_hp < attacker.max_hp:
                interface.display_message(
                    f"{attacker.name} healed himself gaining +{move['damage']} of HP!"
                )
                attacker.healing(move['damage'])
            else:
                interface.display_message(
                    f"{attacker.name} is already full of HP!"
                )

        case 'powers':
            apply_power_effect(
                attacker,
                defender,
                move,
                interface
            )

        case _:
            interface.display_message(Messages.INVALID.value)
            return False
        
    return True

def select_pokemons(player, interface):

    player.delete_all_pokemons_inBattle()

    pokemons_avaliable = sum(
        1 for pokemon in player.pokemons
        if pokemon['stats']
    )

    if pokemons_avaliable > 4:
        space()
        interface.display_message("Select 4 pokemons for the battle...")
            
        while True:
            poke_amount =  4 - len(player.pokemons_inBattle)
    
            if poke_amount <= 0:
                break
    
            pokemons_formatted = []
            for pokemon in player.pokemons:
                if pokemon['stats'] and pokemon not in player.pokemons_inBattle:
                    pokemons_formatted.append(
                        f"{player.pokemons.index(pokemon)}. {pokemon['name']} | "
                        f" atk. {pokemon['attributes']['attack']} | "
                        f" spd. {pokemon['attributes']['speed']} | "
                        f" def. {pokemon['attributes']['defense']}"
                    )
    
            space()
            interface.display_option_menu(
                pokemons_formatted,
                f"Select {poke_amount} pokemons...",
                10
            )
    
            try:
                option = get_option(max_option=len(player.pokemons) - 1)
            except ValueError:
                space()
                interface.display_message(Messages.INVALID.value)
                continue
    
            if player.pokemons[option] not in player.pokemons_inBattle:
                player.add_pokemon_inBattle(player.pokemons[option])
            else:
                space()
                interface.display_message(
                    Messages.POKEMON_ALREADY_SELECTED.value
                )
                continue
    else:
        for pokemon in player.pokemons:
            if pokemon['stats']:
                player.add_pokemon_inBattle(pokemon)

def handle_turn_transition(pokemon, opponent, interface):
    # Check speed blitz
    if pokemon.try_speed_blitz(randint(0, 31), interface):
        return False

    # Check paralysis
    if any(effect['effect'] == 'paralyze' for effect in opponent.effects):
        return False
    return True

def can_use_move(pokemon, move):
    is_normal_attack = (
        move['type'] == 'normal'
        and move['category'] == 'attacks'
    )

    has_enough_sp = pokemon.actual_sp >= (move['sp'] * -1)

    return is_normal_attack or has_enough_sp

def load_pokemon_moves(pokemon, storage):
    for move in pokemon.moves:
        move_loaded = storage.get_move_data(move)
    
        if move_loaded is not None:
            pokemon.load_move(move_loaded)

def load_pokemon(pokemon, pokemon_data, storage):
    pokemon.load_infos(pokemon_data)
    load_pokemon_moves(pokemon, storage)

def battle(bot_pokemons, player, storage, interface, versus_mode = False, exp_multiply = 1):
    select_pokemons(player, interface)
    
    # Set actual pokemon
    actual_bot_pokemon = 0
    actual_player_pokemon = 0

    # instance classes
    bot_pokemon = Pokemon()
    player_pokemon = Pokemon()

    # load infos and moves
    load_pokemon(
        bot_pokemon,
        bot_pokemons[actual_bot_pokemon],
        storage
    )

    load_pokemon(
        player_pokemon,
        player.pokemons_inBattle[actual_player_pokemon],
        storage
    )

    interface.display_message(f"{player_pokemon.name} speed: {player_pokemon.speed} VS {bot_pokemon.name} speed: {bot_pokemon.speed}")

    if bot_pokemon.speed > player_pokemon.speed:
        turn = False # bot turn
    else:
        turn = True # player turn

    interface.display_message(f"{player_pokemon.name if player_pokemon.speed >= bot_pokemon.speed else bot_pokemon.name} starts!")

    while True: # battle starts
        if not turn: # bot attack
            avaliable_moves = [
                move for move in bot_pokemon.loaded_moves
                if can_use_move(bot_pokemon, move)
            ]

            if not avaliable_moves:
                turn = True
                continue

            move_selected = choice(avaliable_moves)

            space()
            interface.display_message(f"{bot_pokemon.name} used {move_selected['name']}!!!")

            if not execute_move(
                bot_pokemon,
                player_pokemon,
                move_selected,
                interface
            ):
                continue
        else:
            # verify if the pokemon index is right
            if actual_bot_pokemon >= len(bot_pokemons) or actual_player_pokemon >= len(player.pokemons_inBattle):
                interface.display_message(Messages.MORE_POKEMONS_THAN_EXPECTED.value)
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
                option = get_option(max_option=4, min_option=1)
            except ValueError:
                interface.display_message(Messages.INVALID.value)
                continue

            match option:
                case 1: # Moves
                    # interface
                    space()
                    interface.display_bars(player_pokemon_bars, player_pokemon.name)
                    interface.display_option_menu(list(f"{player_pokemon.loaded_moves.index(move)}. {move['name']} | DMG: {move['damage']}(+{"5" if player_pokemon.type == move['type'] and move['category'] == 'attacks' else "0"}) | SP: {"+" if move['category'] == 'attacks' and move['type'] == 'normal' else ""}{move['sp']}" for move in player_pokemon.loaded_moves), f"{player_pokemon.name} moves!", 12)


                    try:
                        option = get_option(max_option=len(player_pokemon.loaded_moves) - 1)
                        move_selected = player_pokemon.loaded_moves[option]
                    except ValueError:
                        interface.display_message(Messages.INVALID.value)
                        continue


                    space()
                    interface.display_message(f"{player_pokemon.name} used {move_selected['name']}!!!")

                    if not can_use_move(player_pokemon, move_selected):
                        interface.display_message(Messages.NOT_ENOUGH_SP.value)
                        continue

                    space()

                    if not execute_move(
                        player_pokemon,
                        bot_pokemon,
                        move_selected,
                        interface
                    ):
                        continue
                case 2: # Items
                    if versus_mode: # items are not avaliable in versus mode
                        space()
                        interface.display_message("This option is not avaliable in this mode!")
                        continue
                    else:
                        space()
                        interface.display_bars(player_pokemon_bars, player_pokemon.name)

                        item_list = format_player_items(player.items)

                        # verify if the item is more then 0
                        if len(item_list) > 0:
                            interface.display_option_menu(item_list, "items")
                        else:
                            space()
                            interface.display_message(Messages.EXCEPTION.value)
                            continue

                        try:
                            option = get_option(max_option=len(player.items) - 1)
                        except ValueError:
                            space()
                            interface.display_message(Messages.INVALID.value)
                            continue

                        # get selected item
                        item_name, quantity = get_player_item(player.items, option)

                        space()
                        interface.display_message(f"{player.name} used {item_name}!!!")

                        match item_name:
                            case 'pokeball':
                                # The capture chance is calculated by the actual HP divided to the max HP to get his porcentage
                                # It times 50, and in the other side, we get 100 - 20 to get 75, at least 50 - 75 we get 25
                                # The chance will grows with the porcentage of the HP, if the pokemon have 100 of max HP
                                # And have 50 of actual HP it is 0,5, we gonna get this value and multiply by 50
                                # So we get 25, and now just need to finish the calc, 100-25-25 its 50% of chance to capture
                                #
                                # FORM: 75 - [(Actual HP / Max HP) * 50]
                                #
                                # base chance
                                base_capture_chance = 75
                                # the chance grows with lower life
                                capture_chance_by_actual_life = (bot_pokemon.actual_hp/bot_pokemon.max_hp)*50
                                # final calc of capture chance
                                capture_chance = base_capture_chance - capture_chance_by_actual_life

                                space()
                                interface.display_message(f"{player.name} is trying to capture {bot_pokemon.name}!!!")
                                interface.display_message(f"Chance: {capture_chance:.1f}%")

                                # random value
                                random_value = randint(0, 100)

                                # compares to the capture chance
                                if random_value < capture_chance: # captured
                                    space()
                                    interface.display_message(f"{bot_pokemon.name} captured!!")

                                    bot_pokemon.stats = False

                                    player.add_pokemon(bot_pokemon.get_data())
                                    storage.edit_player_data(player)
                                else: # broke free
                                    space()
                                    interface.display_message(f"{bot_pokemon.name} broke free!")
                                    pass
                            case 'revive':
                                player_pokemons_defeated = []
                                for pokemons in player.pokemons_inBattle:
                                    if not pokemons['stats']:
                                        player_pokemons_defeated.append(pokemons)

                                if not player_pokemons_defeated:
                                    interface.display_message("There are no defeated Pokémon to revive!")
                                    continue

                                space()
                                interface.display_option_menu((f"{player_pokemons_defeated.index(pokemon_defeated)}. {pokemon_defeated['name']}" for pokemon_defeated in player_pokemons_defeated), "Choose a pokemon to revive!", 10)

                                try:
                                    pokemon_option = get_option(max_option=len(player_pokemons_defeated) - 1)
                                except ValueError:
                                    space()
                                    interface.display_message(Messages.INVALID.value)
                                    continue

                                revived_pokemon = player_pokemons_defeated[pokemon_option]

                                revived_pokemon['stats'] = True
                                revived_pokemon['actual_hp'] = revived_pokemon['hp']
                                revived_pokemon['actual_sp'] = revived_pokemon['sp']
                            case 'small_hp_potion': # heals 15 of hp
                                interface.display_message(f"{player.name}'s {player_pokemon.name} is healing 15 of HP!!!")
                                player_pokemon.healing(15)
                            case 'med_hp_potion': # heals 30 of hp
                                interface.display_message(f"{player.name}'s {player_pokemon.name} is healing 30 of HP!!!")
                                player_pokemon.healing(30)
                            case 'big_hp_potion': # heals 50 hp
                                interface.display_message(f"{player.name}'s {player_pokemon.name} is healing 50 of HP!!!")
                                player_pokemon.healing(50)
                            case 'sp_berry': # heals 20 of sp
                                interface.display_message(f"{player.name}'s {player_pokemon.name} is gaining 20 of SP!!!")
                                player_pokemon.generate_sp(20)
                            case 'sp_candy': # heals 40 of sp
                                interface.display_message(f"{player.name}'s {player_pokemon.name} is gaining 40 of SP!!!")
                                player_pokemon.generate_sp(40)
                            case _: # exception
                                space()
                                interface.display_message(Messages.EXCEPTION.value)
                                continue

                        player.use_item(player.items[option])

                        if item_name != 'pokeball':
                            continue # bonus round
                case 3: # More
                    space()
                    interface.display_option_menu(["1. Change pokemon", "2. Exit"])

                    try:
                        option = get_option(min_option=1)
                    except ValueError:
                        space()
                        interface.display_message(Messages.INVALID.value)
                        continue

                    if option == 2:
                        continue

                    match option:
                        case 1: # change pokemon
                            space()
                            interface.display_option_menu((f"{i}. {player.pokemons_inBattle[i]['name']} | stats: {player.pokemons_inBattle[i]['stats']} | active: {"True" if player.pokemons_inBattle[i]['name'] == player_pokemon.name else "False"}" for i in range(0, len(player.pokemons_inBattle))), increase_size_by=10)

                            try:
                                option = get_option(max_option=len(player.pokemons_inBattle)-1)
                            except ValueError:
                                space()
                                interface.display_message(Messages.INVALID.value)
                                continue

                            if player.pokemons_inBattle[option]['stats']:
                                interface.display_message(f"{player_pokemon.name} was resplaced by {player.pokemons_inBattle[option]['name']}")

                                player.pokemons_inBattle[option]['actual_hp'] = player.pokemons_inBattle[option]['hp']
                                player.pokemons_inBattle[option]['actual_sp'] = player.pokemons_inBattle[option]['sp']

                                for pokemon in player.pokemons_inBattle:
                                    if pokemon['name'] == player_pokemon.name:
                                        player.pokemons_inBattle[player.pokemons_inBattle.index(pokemon)] = player_pokemon.get_data_with_actual()

                                actual_player_pokemon = option

                                player_pokemon.loaded_moves = []            

                                load_pokemon(
                                    player_pokemon,
                                    player.pokemons_inBattle[option],
                                    storage
                                )
                            else:
                                space()
                                interface.display_message("This pokemon is defeated, please select other...")
                                continue
                        case _:
                            interface.display_message(Messages.INVALID.value)
                            continue
                case 4: # Run
                    space()
                    interface.display_message(f"{player_pokemon.name} are trying to escape!!!")

                    if randint(0, 30) <= player_pokemon.speed: # escape chance
                        interface.display_message(f"{player_pokemon.name} was fast enough!!!")
                        return False # okay
                    else:
                        interface.display_message(f"{player_pokemon.name} get caught!!!")
                case _: # else
                    interface.display_message(Messages.INVALID.value)
                    break 
        
        if turn:
            if handle_turn_transition(player_pokemon, bot_pokemon, interface):
                turn = not turn
        else:
            if handle_turn_transition(bot_pokemon, player_pokemon, interface):
                turn = not turn

        # effects treatment
        pass_effect_duration(player_pokemon, interface)

        pass_effect_duration(bot_pokemon, interface)

        # verify defeated pokemons
        player_pokemon, player.pokemons_inBattle, actual_player_pokemon = pokemon_defeated(
            player_pokemon,
            player.pokemons_inBattle,
            actual_player_pokemon,
            storage,
            interface,
            True
        )
        
        bot_pokemon, bot_pokemons, actual_bot_pokemon = pokemon_defeated(
            bot_pokemon,
            bot_pokemons,
            actual_bot_pokemon,
            storage,
            interface
        )

        # if player wins
        if all(not poke['stats'] for poke in bot_pokemons):
            space()
            interface.display_message(f"{player.name} wins!!!")

            # exp base
            min_exp_base = 10 * player.level
            max_exp_base = 500 * player.level

            # increase exp 
            if player.increase_exp(randint(min_exp_base * exp_multiply, max_exp_base * exp_multiply)):
                space()
                interface.display_message(f"{player.name} IS LEVEL {player.level}!!!")

                if player.new_pokemon: # new pokemon
                    random_pokemons = get_random_pokemon_datas(storage) # gets 3 random pokemons

                    space()
                    # display in the list
                    interface.display_option_menu((f"{i}. {random_pokemons[i-1]['name']}" for i in range(len(random_pokemons))), "choose your pokemon!!!")

                    try:
                        option = get_option()
                    except ValueError:
                        interface.display_message(Messages.INVALID.value)
                        continue

                    # add to player
                    player.pokemons.append(random_pokemons[option-1])

                    space()
                    # information
                    interface.display_message(f"{random_pokemons[option-1]['name']} was selected!!!")

                    player.new_pokemon = False

            for pokemon in player.pokemons:
                if not pokemon["stats"]:
                    pokemon["stats"] = True
                    pokemon["actual_hp"] = pokemon["hp"]
                    pokemon["actual_sp"] = pokemon["sp"]

            player.delete_all_pokemons_inBattle()
            return True

        if all(not poke['stats'] for poke in player.pokemons_inBattle):
            if all(poke['stats'] == False for poke in player.pokemons):
                space()
                interface.display_message(f"opponent wins!!!")

                for pokemon in player.pokemons:
                    if not pokemon["stats"]:
                        pokemon["stats"] = True

                return False
            else:
                select_pokemons(player, interface)
        




        