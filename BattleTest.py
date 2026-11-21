from src.Interface import Interface
from src.Pokemon import Pokemon
from src.Player import Player
from src.Storage import Storage
from src.Move import Move

player = Player('Jubiu')
storage = Storage()
player.load_player(storage.get_player_data(player.name))
print(player.pokemons)

machamp = Pokemon()
machamp.load_infos(storage.get_pokemon_data('machamp'))
print(machamp.name)