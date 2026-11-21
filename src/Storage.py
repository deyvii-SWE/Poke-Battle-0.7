
from pathlib import Path

import os
import json

class Storage:
    # generation data
    def generate_pokemon_data(self, data):
        # data_example = {
        #         'hp': hp_value,
        #         'sp': sp_value,
        #         'stats': True, True (alive), False (defeated)
        #         'name': 'pokemon_name',
        #         'type': 'type',
        #         'sex': 'sex',
        #         'evolution': 'pokemon_evo_name',
        #         'moves': {}
        # }

        path = Path(f"src/data/pokemons/{data['name']}.json")

        if not path.exists():
            with open(path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

    def generate_move_data(self, data):
        # data_example = {
        #   'category': 'category',
        #   'name': 'move_name',
        #   'type': 'type',
        #   'damage': 'dmg',
        #   'effect': 'effect (confuse for example)',
        #   'sp': 7 (sp needed to land the move)
        # }

        path = Path(f"src/data/pokemons/moves/{data['category']}/{data['name']}.json")

        if not path.exists():
            with open(path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

    def generate_item_data(self, data):
        # data_example = {
        #   'name': 'item_name',
        #   'functions': 'give it a function of what the item does',
        # }
        path = Path(f"src/data/items/{data['name']}.json")

        if not path.exists():
            with open(path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

    # player will work as a save
    def generate_player_data(self, player):
        data = {
          'name': player.name,
          'level': player.level,
          'exp': player.exp,
          'pokemons': player.pokemons,
          'runs': player.runs
        }

        path = Path(f"src/data/player/{data['name']}.json")
        if not path.exists():
            with open(path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

    # get data
    def get_pokemon_data(self, pokemon_name):
        path = Path(f"src/data/pokemons/{pokemon_name}.json")

        if path.exists():
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)

    def get_player_data(self, player_name):
        path = Path(f"src/data/player/{player_name}.json")

        if path.exists():
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)

    # verification functions
    def verify_pokemon(self, pokemon_name):
        path = Path(f"src/data/pokemons/{pokemon_name}.json")
        if path.exists():
            return True
        return False

    # verify and create all folders
    def verify_folders(self):
        if not Path("src/data").exists():
            os.mkdir("src/data")
            os.mkdir("src/data/pokemons")
            os.mkdir("src/data/pokemons/moves")
            os.mkdir("src/data/pokemons/moves/attacks")
            os.mkdir("src/data/pokemons/moves/defenses")
            os.mkdir("src/data/pokemons/moves/healings")
            os.mkdir("src/data/pokemons/moves/powers")
            os.mkdir("src/data/pokemons/moves/powers/neutro")
            os.mkdir("src/data/pokemons/moves/powers/nature")
            os.mkdir("src/data/pokemons/moves/powers/fire")
            os.mkdir("src/data/pokemons/moves/powers/water")
            os.mkdir("src/data/pokemons/moves/powers/earth")
            os.mkdir("src/data/pokemons/moves/powers/fairy")
            os.mkdir("src/data/pokemons/moves/powers/dark")
            os.mkdir("src/data/items")
            os.mkdir("src/data/player")

        if not Path("src/settings").exists():
            os.mkdir("src/settings")

