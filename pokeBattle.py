from src.Interface import Interface
from src.Storage import Storage
from src.Player import Player
from src.Pokemon import Pokemon

# In the distance three towers shines. They are calling you, from the deep darkness, from the highest in the heaven and from far away in the horizons
# ["1. Let me be consumed by the darkness", "2. I want to walk through the heavens", "3. Behind the sun are hidden my secrets"]

def create_player(pokemon_name):
    if storage.verify_pokemon(pokemon_name):
        pokemon_data = storage.get_pokemon_data(pokemon_name)
        player.add_pokemon(pokemon_data)
        player.load_pokemon(pokemon_data)
        storage.generate_player_data(player)

interface = Interface()
storage = Storage()
player = Player("Jubiu")
pokemon = Pokemon()
storage.verify_folders()

shadow_fang = {
    'category': 'attacks',
    'name': 'shadow_fang',
    'type': 'dark',
    'damage': 12,
    'effect': None,
    'sp': 8
}

dinamic_push = {
    'category': 'attacks',
    'name': 'dinamic_push',
    'type': 'fighter',
    'damage': 32,
    'effect': None,
    'sp': 50
}

storage.generate_move_data(shadow_fang)
storage.generate_move_data(dinamic_push)
    
gengar_data = {
    'hp': 50,
    'sp': 75,
    'stats': True,
    'name': 'gengar',
    'type': 'dark',
    'sex': 'male',
    'evolution': None,
    'moves': [
        shadow_fang
    ]
}

machamp_data = {
    'hp': 65,
    'sp': 100,
    'stats': True,
    'name': 'machamp',
    'type': 'fighter',
    'sex': 'male',
    'evolution': None,
    'moves': [
        dinamic_push
    ]
}

pokemon.load_infos(gengar_data)
storage.generate_pokemon_data(gengar_data)
storage.generate_pokemon_data(machamp_data)

create_player("gengar")

# starting the battle test and battle logics creationg