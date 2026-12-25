from random import sample

def space():
    print("\n"*40)

def get_option(max_option = 2, min_option = 0, text = "Option", allow_none_type = False):
    option = input(f" +- {text}: ").strip()

    if option == '':
        if allow_none_type:
            return None
        raise ValueError

    option = int(option)

    if option < min_option or option > max_option:
        raise ValueError
    
    return option

def format_player_items(items):
    item_list = []

    for index, item_data in enumerate(items):
        item, quantity = next(iter(item_data.items()))

        item_list.append(
            f"{index}. {item} | Qnt: {quantity}"
        )

    return item_list

def get_player_item(items, index):
    item_data = items[index]
    item_name = next(iter(item_data))
    quantity = item_data[item_name]

    return item_name, quantity

def get_random_pokemon_datas(storage, amount = 3):
    # get all pokemons
    pokemon_datas = storage.get_datas_in_folder("pokemons")

    # filter avaliable pokemons
    available_pokemons = [
        data['name']
        for data in pokemon_datas
        if data['rarity'] not in ("Boss", "Divinity")
    ]

    if amount < 0 or amount > len(available_pokemons):
        raise ValueError("Invalid amount of Pokémon requested")

    # Select random pokemons
    select_pokemons = sample(available_pokemons, amount)

    # Load pokemon data
    pokemons = [
        storage.get_pokemon_data(name)
        for name in select_pokemons
    ]

    return pokemons