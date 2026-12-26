
from pathlib import Path

import src.PokeDataSet as pds
import json
import copy

import os
import sys

class Storage:
    def __init__(self):
        self.DATA_DIR = Path(__file__).resolve().parent / "data"

        if getattr(sys, "frozen", False):
            if sys.platform == "win32":
                USER_DATA_DIR = Path(os.getenv("APPDATA", Path.home())) / "Poke-Battle"
            else:
                USER_DATA_DIR = Path(
                    os.getenv("XDG_DATA_HOME", Path.home() / ".local" / "share")
                ) / "poke-battle"

            self.PLAYER_DIR = USER_DATA_DIR / "player"
        else:
            self.PLAYER_DIR = self.DATA_DIR / "player"

    # player will work as a save
    def generate_player_data(self, player):
        data = {
          'name': player.name,
          'level': player.level,
          'exp': player.exp,
          'pokemons': player.pokemons,
          'runs': player.runs,
          'arcade': player.arcade, # amount of consecutive wins in versus mode
        }

        path = self.PLAYER_DIR / f"{data['name']}.json"
        if not path.exists():
            with open(path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

    # get data
    def get_pokemon_data(self, pokemon_name):
        pokemon = next(
            (pokemon for pokemon in pds.POKEMONS if pokemon['name'] == pokemon_name),
            None
        )

        return copy.deepcopy(pokemon) if pokemon else None

    def get_player_data(self, player_name):
        path = self.PLAYER_DIR / f"{player_name}.json"

        if not path.exists():
            raise FileNotFoundError(f"Player file not found: {path}")

        return json.loads(path.read_text(encoding="utf-8"))

    # a flexible function to get everything in the folder
    def get_datas_in_folder(self, list_name):
        match list_name:
            case "moves":
                return pds.MOVES
            case "pokemons":
                return pds.POKEMONS
            case "items":
                return pds.ITEMS
            case "player":
                return list(self.PLAYER_DIR.iterdir())
            case _:
                raise ValueError(f"Unknown data folder: {list_name}")

    def get_move_data(self, move_name):
        return next(
            (move for move in pds.MOVES if move['name'] == move_name),
            None
        )

    def delete_player_data(self, player_name):
        path = self.PLAYER_DIR / f"{player_name}.json"

        if path.exists():
            path.unlink()

    # edit data
    def edit_player_data(self, player):
        path = self.PLAYER_DIR / f"{player.name}.json"

        player_data = {
            'name': player.name,
            'level': player.level,
            'exp': player.exp,
            'pokemons': player.pokemons,
            'runs': player.runs,
            'arcade': player.arcade,
        }

        if not path.exists():
            raise FileNotFoundError(f"Player file not found: {path}")

        path.write_text(
            json.dumps(player_data, indent=4, ensure_ascii=False),
            encoding="utf-8"
        )
        
    # verification functions
    def verify_pokemon(self, pokemon_name):
        return self.get_pokemon_data(pokemon_name) is not None

    # create all folders
    def create_folders(self):
        self.PLAYER_DIR.mkdir(parents=True, exist_ok=True)

