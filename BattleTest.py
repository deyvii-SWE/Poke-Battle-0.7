from src.Interface import Interface
from src.Pokemon import Pokemon
from src.Player import Player
from src.Storage import Storage
from src.Move import Move

interface = Interface()

player = Player('Jubiu')
storage = Storage()
player.load_player(storage.get_player_data(player.name))
print(player.pokemons)

machamp = Pokemon()
machamp.load_infos(storage.get_pokemon_data('machamp'))
print(machamp.name)

gengar = Pokemon()
gengar.load_infos(player.pokemons[0])
print(gengar.name)

machamp_bars = (
    ('hp', machamp.max_hp, machamp.actual_hp),
    ('sp', machamp.max_sp, machamp.actual_sp)
)

gengar_player_bars = (
    ('hp', gengar.max_hp, gengar.actual_hp),
    ('sp', gengar.max_sp, gengar.actual_sp)
)

print(machamp_bars)
print(gengar_player_bars, (str(gengar.name) + " (Player)"))
print()
interface.display_battle_interface(machamp_bars, machamp.name, gengar_player_bars, gengar.name)
try:
    option = int(input(" +- Option: "))
except ValueError:
    interface.display_message("Invalid option!")