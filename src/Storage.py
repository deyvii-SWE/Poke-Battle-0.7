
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
        path = Path(f"src/data/pokemons/{pokemon_name}")

        if path.exists():
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)

    def get_player_data(self, player_name):
        path = Path(f"src/data/player/{player_name}.json")

        if path.exists():
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)

    # a flexible function to get everything in the folder
    def get_datas_in_folder(self, folder_name):
        base_path = Path("src/data")

        if "moves" in folder_name:
            path = base_path / "pokemons" / folder_name
        else:
            path = base_path / folder_name

        return list(path.iterdir())

    def get_move_data(self, move_name):
        base_path = Path("src/data/pokemons/moves")
        folders_in = list(base_path.iterdir())

        # search inside all attacks, defenses, healings and powers moves dirs
        for folder in folders_in:
            for files in list(Path(folder).iterdir()):
                if move_name in str(files):
                    with open(folder / move_name, "r", encoding="utf-8") as file:
                        data = json.load(file)

        return data

    # deletes
    def delete_pokemon_data(self, pokemon_name):
        path = Path(f"src/data/pokemons/{pokemon_name}.json")
        
        if path.exists():
            os.remove(path)

    def delete_move_data(self, category, move_name):
            print(move_name)
            path = Path(f"src/data/pokemons/moves/{category}/{move_name}.json")
            
            if path.exists():
                print("Exists")
                os.remove(path)

    # edit data
    def edit_pokemon_data(self, pokemon_data, old_name = None):
        if old_name is None:
            path = Path(f"src\\data\\pokemons\\{pokemon_data['name']}.json")
        else:
            path = Path(f"src\\data\\pokemons\\{old_name}.json")
            path = path.rename(f"src\\data\\pokemons\\{pokemon_data['name']}.json")

        if path.exists():
            with open(path, "w", encoding="utf-8") as file:
                json.dump(pokemon_data, file, indent=4, ensure_ascii=False)
        else:
            self.generate_pokemon_data(pokemon_data)

    def edit_move_data(self, category, move_data, old_name = None):
        if old_name is None:
            path = Path(f"src\\data\\pokemons\\moves\\{category}\\{move_data['name']}.json")
        else:
            path = Path(f"src\\data\\pokemons\\moves\\{category}\\{old_name}.json")
            path = path.rename(f"src\\data\\pokemons\\moves\\{category}\\{move_data['name']}.json")

        if path.exists():
            with open(path, "w", encoding="utf-8") as file:
                json.dump(move_data, file, indent=4, ensure_ascii=False)
        else:
            self.generate_pokemon_data(move_data)
    # verification functions
    def verify_pokemon(self, pokemon_name):
        path = Path(f"src/data/pokemons/{pokemon_name}.json")
        if path.exists():
            return True
        return False

    # create all folders
    def create_folders(self):
        Path("src/data").mkdir(parents=True, exist_ok=True)
        Path("src/data/pokemons").mkdir(parents=True, exist_ok=True)
        Path("src/data/pokemons/moves").mkdir(parents=True, exist_ok=True)
        Path("src/data/pokemons/moves/attacks").mkdir(parents=True, exist_ok=True)
        Path("src/data/pokemons/moves/defenses").mkdir(parents=True, exist_ok=True)
        Path("src/data/pokemons/moves/healings").mkdir(parents=True, exist_ok=True)
        Path("src/data/pokemons/moves/powers").mkdir(parents=True, exist_ok=True)
        Path("src/data/items").mkdir(parents=True, exist_ok=True)
        Path("src/data/player").mkdir(parents=True, exist_ok=True)

