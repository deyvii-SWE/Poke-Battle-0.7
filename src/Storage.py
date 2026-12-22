
from pathlib import Path

import src.PokeDataSet as pds
import os
import json

class Storage:
    # generation data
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
    def generate_player_data(self, data):
        data = {
          'name': data['name'],
          'level': data['level'],
          'exp': data['exp'],
          'pokemons': data['pokemons'],
          'runs': data['runs'],
          'arcade': data['arcade'], # amount of consecutive wins in versus mode
          'paths_finished': 0
        }

        path = Path(f"src/data/player/{data['name']}.json")
        if not path.exists():
            with open(path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

    # get data
    def get_pokemon_data(self, pokemon_name):
        for pokemon in pds.POKEMONS:
            if pokemon['name'] == pokemon_name:
                return pokemon
        return None

    def get_player_data(self, player_name):
        path = Path(f"src/data/player/{player_name}")

        if path.exists():
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)

    # a flexible function to get everything in the folder
    def get_datas_in_folder(self, list_name):
        try:
            match list_name:
                case "moves":
                    return pds.MOVES
                case "pokemons":
                    return pds.POKEMONS
                case "items":
                    return pds.ITEMS
                case "player":
                    path = Path("src/data/player")
                    return list(path.iterdir())
        except Exception as e:
            print(e)

    def get_move_data(self, move_name):
        for move in pds.MOVES:
            if move['name'] == move_name:
                return move
        return None

    def delete_player_data(self, player_name):
        path = Path(f"src/data/player/{player_name}.json")

        if path.exists():
            os.remove(path)

    # edit data
    def edit_player_data(self, name, level, exp, pokemons, runs, arcade, paths_finished):
        path = Path(f"src/data/player/{name}.json")

        player_data = {
            'name': name,
            'level': level,
            'exp': exp,
            'pokemons': pokemons,
            'runs': runs,
            'arcade': arcade,
            'paths_finished': paths_finished
        }

        if path.exists():
            with open(path, "w", encoding="utf-8") as file:
                json.dump(player_data, file, indent=4, ensure_ascii=False)
        else:
            raise FileNotFoundError
        
    # verification functions
    def verify_pokemon(self, pokemon_name):
        for pokemon in pds.POKEMONS:
            if pokemon['name'] == pokemon_name:
                return True
        return False

    # create all folders
    def create_folders(self):
        Path("src/data/player").mkdir(parents=True, exist_ok=True)

# POKEMON DATA EXAMPLE
# data_example = {
        #         'hp': hp_value,
        #         'sp': sp_value,
        #         'stats': True, True (alive), False (defeated)
        #         'name': 'pokemon_name',
        #         'type': 'type',
        #         'sex': 'sex',
        #         'evolution': 'pokemon_evo_name',
        #         'attributes': [ attributes will rise with power by DEFAULT they will be 0 | MAX STATS IS 10
        #               'defense': 0 increase the demage resistence 
        #               'speed': 0 pokemons with higher speed attacks first # this one can have a initial value
        #               'attack': 0 increase a little bit the damage (we could do like the value of the attack times 2, like if the atribute is 1 in the final will sum 2)
        #          ],
        #         'moves': {}
        # }

# MOVE DATA EXAMPLE
# data_example = {
        #   'category': 'category',
        #   'name': 'move_name',
        #   'type': 'type',
        #   'damage': 'dmg',
        #   'effect': 'effect (confuse for example)',
        #   'effect_duration': (integer if the move have an effect else None)
        #   'sp': 7 (sp needed to land the move)
        # }
