
from pathlib import Path

import os
import json

class Storage:
    # massive generatation data
    def massive_pokemon_generation(self):
        pokemons_data = [
            {
                'hp': 95, 'sp': 20, 'stats': True,
                'name': 'Bulbasaur', 'type': 'nature', 'sex': 'male',
                'evolution': 'Ivysaur',
                'moves': ['Vine Whip', 'Thorn Strike', 'Leaf Barrier', 'Nature Pulse']
            },
            {
                'hp': 125, 'sp': 25, 'stats': True,
                'name': 'Ivysaur', 'type': 'nature', 'sex': 'female',
                'evolution': 'Venusaur',
                'moves': ['Root Punch', 'Bramble Rush', 'Thorn Armor', 'Wild Growth']
            },
            {
                'hp': 90, 'sp': 20, 'stats': True,
                'name': 'Charmander', 'type': 'fire', 'sex': 'male',
                'evolution': 'Charmeleon',
                'moves': ['Flame Claw', 'Ember Kick', 'Flame Guard', 'Warm Embrace']
            },
            {
                'hp': 120, 'sp': 25, 'stats': True,
                'name': 'Charmeleon', 'type': 'fire', 'sex': 'female',
                'evolution': 'Charizard',
                'moves': ['Blazing Rush', 'Inferno Strike', 'Molten Shell', 'Overheat']
            },
            {
                'hp': 105, 'sp': 25, 'stats': True,
                'name': 'Squirtle', 'type': 'water', 'sex': 'male',
                'evolution': 'Wartortle',
                'moves': ['Water Jet', 'Tidal Punch', 'Water Shield', 'Aqua Renewal']
            },
            {
                'hp': 135, 'sp': 30, 'stats': True,
                'name': 'Wartortle', 'type': 'water', 'sex': 'female',
                'evolution': 'Blastoise',
                'moves': ['Aqua Slam', 'Whirlpool Strike', 'Tidal Barrier', 'Tidal Focus']
            },
            {
                'hp': 85, 'sp': 25, 'stats': True,
                'name': 'Oddish', 'type': 'nature', 'sex': 'male',
                'evolution': 'Gloom',
                'moves': ['Vine Whip', 'Root Punch', 'Ancient Roots', 'Forest Blessing']
            },
            {
                'hp': 115, 'sp': 30, 'stats': True,
                'name': 'Gloom', 'type': 'nature', 'sex': 'female',
                'evolution': 'Vileplume',
                'moves': ['Solar Fang', 'Thorn Strike', 'Leaf Barrier', 'Photosynthesis']
            },
            {
                'hp': 75, 'sp': 35, 'stats': True,
                'name': 'Abra', 'type': 'psychic', 'sex': 'male',
                'evolution': 'Kadabra',
                'moves': ['Mind Jab', 'Psychic Palm', 'Mind Veil', 'Mental Recovery']
            },
            {
                'hp': 105, 'sp': 40, 'stats': True,
                'name': 'Kadabra', 'type': 'psychic', 'sex': 'female',
                'evolution': 'Alakazam',
                'moves': ['Mind Breaker', 'Astral Strike', 'Psychic Wall', 'Psychic Focus']
            },
            {
                'hp': 110, 'sp': 20, 'stats': True,
                'name': 'Machop', 'type': 'fighter', 'sex': 'male',
                'evolution': 'Machoke',
                'moves': ['Iron Fist', 'Combat Rush', 'Iron Stance', 'Battle Instinct']
            },
            {
                'hp': 145, 'sp': 25, 'stats': True,
                'name': 'Machoke', 'type': 'fighter', 'sex': 'female',
                'evolution': 'Machamp',
                'moves': ['Crushing Blow', 'Titan Fist', 'Warrior Guard', 'Iron Defense']
            },
            {
                'hp': 120, 'sp': 20, 'stats': True,
                'name': 'Geodude', 'type': 'rock', 'sex': 'male',
                'evolution': 'Graveler',
                'moves': ['Stone Bash', 'Granite Fist', 'Stone Skin', 'Stone Focus']
            },
            {
                'hp': 155, 'sp': 25, 'stats': True,
                'name': 'Graveler', 'type': 'rock', 'sex': 'female',
                'evolution': 'Golem',
                'moves': ['Boulder Crash', 'Mountain Breaker', 'Granite Fortress', 'Iron Defense']
            },
            {
                'hp': 90, 'sp': 30, 'stats': True,
                'name': 'Zubat', 'type': 'dark', 'sex': 'male',
                'evolution': 'Golbat',
                'moves': ['Shadow Bite', 'Dark Claw', 'Shadow Cloak', 'Dark Recovery']
            },
            {
                'hp': 125, 'sp': 35, 'stats': True,
                'name': 'Golbat', 'type': 'dark', 'sex': 'female',
                'evolution': 'Crobat',
                'moves': ['Night Slash', 'Abyssal Fang', 'Dark Sanctuary', 'Nightmare Aura']
            },
            {
                'hp': 95, 'sp': 30, 'stats': True,
                'name': 'Clefairy', 'type': 'fairy', 'sex': 'female',
                'evolution': 'Clefable',
                'moves': ['Fairy Touch', 'Enchanted Strike', 'Fairy Veil', 'Fairy Dust']
            },
            {
                'hp': 115, 'sp': 35, 'stats': True,
                'name': 'Jigglypuff', 'type': 'normal', 'sex': 'female',
                'evolution': 'Wigglytuff',
                'moves': ['Quick Tackle', 'Rapid Strike', 'Natural Reflex', 'Mystic Charm']
            },
            {
                'hp': 110, 'sp': 25, 'stats': True,
                'name': 'Eevee', 'type': 'normal', 'sex': 'male',
                'evolution': None,
                'moves': ['Heavy Impact', 'Final Impact', 'Iron Defense', 'Nature Pulse']
            },
            {
                'hp': 105, 'sp': 25, 'stats': True,
                'name': 'Psyduck', 'type': 'water', 'sex': 'male',
                'evolution': 'Golduck',
                'moves': ['Deep Current', 'Tidal Punch', 'Water Shield', 'Ocean Grace']
            },
            {
                'hp': 100, 'sp': 30, 'stats': True,
                'name': 'Pikachu', 'type': 'electric', 'sex': 'male',
                'evolution': 'Raichu',
                'moves': ['Quick Tackle', 'Iron Defense', 'Thunder Strike', 'Static Shock']
            }
        ]

        for pokemon in pokemons_data:
            path = Path(f"src/data/pokemons/{pokemon['name']}.json")
            if not path.exists():
                with open(path, "w", encoding="utf-8") as file:
                    json.dump(pokemon, file, indent=4, ensure_ascii=False)

    def massive_move_generation(self):
        moves_data = [
            # =========================
            # ATTACKS (40) - RECOVER SP
            # =========================

            {'category': 'attacks', 'name': 'Vine Whip', 'type': 'nature', 'damage': 12, 'effect': None, 'sp': -3},
            {'category': 'attacks', 'name': 'Thorn Strike', 'type': 'nature', 'damage': 19, 'effect': None, 'sp': -5},
            {'category': 'attacks', 'name': 'Flame Claw', 'type': 'fire', 'damage': 17, 'effect': 'burn', 'sp': -4},
            {'category': 'attacks', 'name': 'Blazing Rush', 'type': 'fire', 'damage': 24, 'effect': None, 'sp': -6},
            {'category': 'attacks', 'name': 'Water Jet', 'type': 'water', 'damage': 14, 'effect': None, 'sp': -4},
            {'category': 'attacks', 'name': 'Aqua Slam', 'type': 'water', 'damage': 22, 'effect': None, 'sp': -5},
            {'category': 'attacks', 'name': 'Mind Jab', 'type': 'psychic', 'damage': 15, 'effect': 'confuse', 'sp': -4},
            {'category': 'attacks', 'name': 'Psychic Palm', 'type': 'psychic', 'damage': 23, 'effect': None, 'sp': -6},
            {'category': 'attacks', 'name': 'Iron Fist', 'type': 'fighter', 'damage': 18, 'effect': None, 'sp': -4},
            {'category': 'attacks', 'name': 'Crushing Blow', 'type': 'fighter', 'damage': 27, 'effect': None, 'sp': -6},
            {'category': 'attacks', 'name': 'Stone Bash', 'type': 'rock', 'damage': 16, 'effect': None, 'sp': -4},
            {'category': 'attacks', 'name': 'Boulder Crash', 'type': 'rock', 'damage': 25, 'effect': 'stun', 'sp': -6},
            {'category': 'attacks', 'name': 'Shadow Bite', 'type': 'dark', 'damage': 18, 'effect': None, 'sp': -4},
            {'category': 'attacks', 'name': 'Night Slash', 'type': 'dark', 'damage': 26, 'effect': None, 'sp': -6},
            {'category': 'attacks', 'name': 'Fairy Touch', 'type': 'fairy', 'damage': 13, 'effect': 'confuse', 'sp': -3},
            {'category': 'attacks', 'name': 'Pixie Strike', 'type': 'fairy', 'damage': 22, 'effect': None, 'sp': -5},
            {'category': 'attacks', 'name': 'Quick Tackle', 'type': 'normal', 'damage': 12, 'effect': None, 'sp': -3},
            {'category': 'attacks', 'name': 'Heavy Impact', 'type': 'normal', 'damage': 24, 'effect': None, 'sp': -6},
            {'category': 'attacks', 'name': 'Root Punch', 'type': 'nature', 'damage': 21, 'effect': 'stun', 'sp': -5},
            {'category': 'attacks', 'name': 'Solar Fang', 'type': 'nature', 'damage': 29, 'effect': 'burn', 'sp': -7},
            {'category': 'attacks', 'name': 'Ember Kick', 'type': 'fire', 'damage': 20, 'effect': None, 'sp': -5},
            {'category': 'attacks', 'name': 'Inferno Strike', 'type': 'fire', 'damage': 30, 'effect': 'burn', 'sp': -7},
            {'category': 'attacks', 'name': 'Tidal Punch', 'type': 'water', 'damage': 19, 'effect': None, 'sp': -5},
            {'category': 'attacks', 'name': 'Deep Current', 'type': 'water', 'damage': 28, 'effect': 'slow', 'sp': -7},
            {'category': 'attacks', 'name': 'Mind Breaker', 'type': 'psychic', 'damage': 20, 'effect': 'confuse', 'sp': -5},
            {'category': 'attacks', 'name': 'Astral Strike', 'type': 'psychic', 'damage': 31, 'effect': None, 'sp': -7},
            {'category': 'attacks', 'name': 'Combat Rush', 'type': 'fighter', 'damage': 22, 'effect': None, 'sp': -5},
            {'category': 'attacks', 'name': 'Titan Fist', 'type': 'fighter', 'damage': 32, 'effect': 'stun', 'sp': -8},
            {'category': 'attacks', 'name': 'Granite Fist', 'type': 'rock', 'damage': 21, 'effect': None, 'sp': -5},
            {'category': 'attacks', 'name': 'Mountain Breaker', 'type': 'rock', 'damage': 33, 'effect': 'stun', 'sp': -8},
            {'category': 'attacks', 'name': 'Dark Claw', 'type': 'dark', 'damage': 22, 'effect': None, 'sp': -5},
            {'category': 'attacks', 'name': 'Abyssal Fang', 'type': 'dark', 'damage': 31, 'effect': 'confuse', 'sp': -7},
            {'category': 'attacks', 'name': 'Enchanted Strike', 'type': 'fairy', 'damage': 20, 'effect': None, 'sp': -5},
            {'category': 'attacks', 'name': 'Moonlight Kiss', 'type': 'fairy', 'damage': 29, 'effect': 'confuse', 'sp': -7},
            {'category': 'attacks', 'name': 'Rapid Strike', 'type': 'normal', 'damage': 19, 'effect': None, 'sp': -4},
            {'category': 'attacks', 'name': 'Final Impact', 'type': 'normal', 'damage': 34, 'effect': 'stun', 'sp': -8},
            {'category': 'attacks', 'name': 'Bramble Rush', 'type': 'nature', 'damage': 25, 'effect': None, 'sp': -6},
            {'category': 'attacks', 'name': 'Volcanic Claw', 'type': 'fire', 'damage': 35, 'effect': 'burn', 'sp': -8},
            {'category': 'attacks', 'name': 'Whirlpool Strike', 'type': 'water', 'damage': 32, 'effect': None, 'sp': -7},
            {'category': 'attacks', 'name': 'Meteor Punch', 'type': 'rock', 'damage': 36, 'effect': 'stun', 'sp': -9},
            {'category': 'attacks', 'name': 'Spark Tackle', 'type': 'electric', 'damage': 15, 'effect': None, 'sp': -4},
            {'category': 'attacks', 'name': 'Thunder Punch', 'type': 'electric', 'damage': 22, 'effect': 'paralyze', 'sp': -5},

            # =========================
            # DEFENSES (20)
            # =========================

            {'category': 'defenses', 'name': 'Leaf Barrier', 'type': 'nature', 'damage': 0, 'effect': 'shield', 'sp': 5},
            {'category': 'defenses', 'name': 'Thorn Armor', 'type': 'nature', 'damage': 0, 'effect': 'reflect', 'sp': 8},
            {'category': 'defenses', 'name': 'Flame Guard', 'type': 'fire', 'damage': 0, 'effect': 'shield', 'sp': 6},
            {'category': 'defenses', 'name': 'Infernal Armor', 'type': 'fire', 'damage': 0, 'effect': 'reflect', 'sp': 9},
            {'category': 'defenses', 'name': 'Water Shield', 'type': 'water', 'damage': 0, 'effect': 'shield', 'sp': 5},
            {'category': 'defenses', 'name': 'Tidal Barrier', 'type': 'water', 'damage': 0, 'effect': 'reduce_damage', 'sp': 7},
            {'category': 'defenses', 'name': 'Mind Veil', 'type': 'psychic', 'damage': 0, 'effect': 'block_status', 'sp': 6},
            {'category': 'defenses', 'name': 'Psychic Wall', 'type': 'psychic', 'damage': 0, 'effect': 'shield', 'sp': 9},
            {'category': 'defenses', 'name': 'Iron Stance', 'type': 'fighter', 'damage': 0, 'effect': 'reduce_damage', 'sp': 5},
            {'category': 'defenses', 'name': 'Warrior Guard', 'type': 'fighter', 'damage': 0, 'effect': 'shield', 'sp': 8},
            {'category': 'defenses', 'name': 'Stone Skin', 'type': 'rock', 'damage': 0, 'effect': 'reduce_damage', 'sp': 5},
            {'category': 'defenses', 'name': 'Granite Fortress', 'type': 'rock', 'damage': 0, 'effect': 'shield', 'sp': 9},
            {'category': 'defenses', 'name': 'Shadow Cloak', 'type': 'dark', 'damage': 0, 'effect': 'evasion', 'sp': 7},
            {'category': 'defenses', 'name': 'Dark Sanctuary', 'type': 'dark', 'damage': 0, 'effect': 'block_status', 'sp': 8},
            {'category': 'defenses', 'name': 'Fairy Veil', 'type': 'fairy', 'damage': 0, 'effect': 'block_status', 'sp': 5},
            {'category': 'defenses', 'name': 'Mystic Protection', 'type': 'fairy', 'damage': 0, 'effect': 'shield', 'sp': 8},
            {'category': 'defenses', 'name': 'Natural Reflex', 'type': 'normal', 'damage': 0, 'effect': 'evasion', 'sp': 5},
            {'category': 'defenses', 'name': 'Iron Defense', 'type': 'normal', 'damage': 0, 'effect': 'reduce_damage', 'sp': 7},
            {'category': 'defenses', 'name': 'Ancient Roots', 'type': 'nature', 'damage': 0, 'effect': 'regeneration', 'sp': 8},
            {'category': 'defenses', 'name': 'Molten Shell', 'type': 'fire', 'damage': 0, 'effect': 'reduce_damage', 'sp': 7},

            # =========================
            # HEALINGS (10)
            # =========================

            {'category': 'healings', 'name': 'Nature Pulse', 'type': 'nature', 'damage': 0, 'effect': 'heal_20', 'sp': 6},
            {'category': 'healings', 'name': 'Forest Blessing', 'type': 'nature', 'damage': 0, 'effect': 'heal_35', 'sp': 10},
            {'category': 'healings', 'name': 'Warm Embrace', 'type': 'fire', 'damage': 0, 'effect': 'heal_20', 'sp': 6},
            {'category': 'healings', 'name': 'Aqua Renewal', 'type': 'water', 'damage': 0, 'effect': 'heal_25', 'sp': 7},
            {'category': 'healings', 'name': 'Ocean Grace', 'type': 'water', 'damage': 0, 'effect': 'heal_40', 'sp': 11},
            {'category': 'healings', 'name': 'Mental Recovery', 'type': 'psychic', 'damage': 0, 'effect': 'heal_20', 'sp': 6},
            {'category': 'healings', 'name': 'Soul Restoration', 'type': 'psychic', 'damage': 0, 'effect': 'heal_35', 'sp': 10},
            {'category': 'healings', 'name': 'Fairy Dust', 'type': 'fairy', 'damage': 0, 'effect': 'heal_25', 'sp': 7},
            {'category': 'healings', 'name': 'Lunar Healing', 'type': 'fairy', 'damage': 0, 'effect': 'heal_40', 'sp': 11},
            {'category': 'healings', 'name': 'Dark Recovery', 'type': 'dark', 'damage': 0, 'effect': 'heal_30', 'sp': 9},

            # =========================
            # POWERS (10)
            # =========================

            {'category': 'powers', 'name': 'Photosynthesis', 'type': 'nature', 'damage': 0, 'effect': 'increase_attack', 'sp': 7},
            {'category': 'powers', 'name': 'Wild Growth', 'type': 'nature', 'damage': 0, 'effect': 'increase_defense', 'sp': 8},
            {'category': 'powers', 'name': 'Overheat', 'type': 'fire', 'damage': 0, 'effect': 'increase_attack', 'sp': 7},
            {'category': 'powers', 'name': 'Flame Aura', 'type': 'fire', 'damage': 0, 'effect': 'increase_speed', 'sp': 8},
            {'category': 'powers', 'name': 'Tidal Focus', 'type': 'water', 'damage': 0, 'effect': 'increase_defense', 'sp': 7},
            {'category': 'powers', 'name': 'Psychic Focus', 'type': 'psychic', 'damage': 0, 'effect': 'increase_attack', 'sp': 8},
            {'category': 'powers', 'name': 'Battle Instinct', 'type': 'fighter', 'damage': 0, 'effect': 'increase_attack', 'sp': 7},
            {'category': 'powers', 'name': 'Stone Focus', 'type': 'rock', 'damage': 0, 'effect': 'increase_defense', 'sp': 7},
            {'category': 'powers', 'name': 'Nightmare Aura', 'type': 'dark', 'damage': 0, 'effect': 'reduce_enemy_attack', 'sp': 8},
            {'category': 'powers', 'name': 'Mystic Charm', 'type': 'fairy', 'damage': 0, 'effect': 'increase_speed', 'sp': 7},
        ]

        for move in moves_data:
            path = Path(f"src/data/pokemons/moves/{move['category']}/{move['name']}.json")
            if not path.exists():
                with open(path, "w", encoding="utf-8") as file:
                    json.dump(move, file, indent=4, ensure_ascii=False)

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
        #         'attributes': [ attributes will rise with power by DEFAULT they will be 0
        #               'defense': 0 increase the demage resistence 
        #               'speed': 0 pokemons with higher speed attacks first # this one can have a initial value
        #               'attack': 0 increase a little bit the damage (we could do like the value of the attack times 2, like if the atribute is 1 in the final will sum 2)
        #          ],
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
        #   'effect_duration': (integer if the move have an effect else None)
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
    def generate_player_data(self, data):
        data = {
          'name': data['name'],
          'level': data['level'],
          'exp': data['exp'],
          'pokemons': data['pokemons'],
          'runs': data['runs'],
          'arcade': data['arcade'] # amount of consecutive wins in versus mode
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
        path = Path(f"src/data/player/{player_name}")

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
            path = Path(f"src/data/pokemons/moves/{category}/{move_name}.json")
            
            if path.exists():
                os.remove(path)

    def delete_player_data(self, player_name):
        path = Path(f"src/data/player/{player_name}.json")

        if path.exists():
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

