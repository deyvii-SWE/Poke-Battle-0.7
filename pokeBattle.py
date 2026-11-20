from src.Interface import Interface
from src.Storage import Storage
from src.Player import Player

# In the distance three towers shines. They are calling you, from the deep darkness, from the highest in the heaven and from far away in the horizons
# ["1. Let me be consumed by the darkness", "2. I want to walk through the heavens", "3. Behind the sun are hidden my secrets"]

def create_player(pokemon_name):
    if storage.verify_pokemon(pokemon_name):
        player.add_pokemon(pokemon_name)
        player.load_pokemon(storage.get_pokemon_data(pokemon_name))
        storage.generate_player_data(player)
        print(player.loaded_pokemons)

interface = Interface()
storage = Storage()
player = Player("Jubiu")
storage.verify_folders()

gengar_data = {
    'hp': 50,
    'sp': 75,
    'name': 'gengar',
    'type': 'dark',
    'sex': 'male',
    'evolution': None,
    'moves': {}
}

storage.generate_pokemon_data(gengar_data)

create_player("gengar")

# next step, create a pokemon and item classes, it will make everything a lot more easier.