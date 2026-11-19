
from pathlib import Path
import os

class Storage:
    def verify_folders(self):
        if not Path("src/data").exists():
            os.mkdir("src/data")
            os.mkdir("src/data/pokemons")
            os.mkdir("src/data/items")
            os.mkdir("src/data/player")
            os.mkdir("src/data/save")

        if not Path("src/settings").exists():
            os.mkdir("src/settings")

