
class Pokemon:
    def __init__(self, hp=0, sp=0, name='Unamed', type_='Natural', sex='Undefined', evolution=None, moves=[]):
        self.max_hp = hp
        self.actual_hp = self.max_hp
        self.max_sp = sp
        self.actual_sp = self.max_sp
        self.stats = True
        self.name = name
        self.type = type_
        self.sex = sex
        self.evolution = evolution
        self.moves = moves
        self.loaded_moves = []
        self.effects = []
        self.rarity = 'Normal'
        self.speed = 0
        self.defense = 0
        self.attack = 0
        self.extra_def = 0
        self.extra_spd = 0
        self.extra_atk = 0
        self.speed_blitz = True

    def get_defense(self):
        return self.defense + self.extra_def

    def get_attack(self):
        return self.attack + self.extra_atk

    def get_speed(self):
        return self.speed + self.extra_spd

    def try_speed_blitz(self, chance, interface):
        # if total speed be more then 7 speed blitz is avaliable
        # speed blitz means that the pokemon can attack two times
        if self.speed + self.extra_spd >= 7:
            # the pokemon cant attack like 3, 4, 5 times JUST 2, thats why we need it
            if self.speed_blitz:
                # chance of speed blitz
                if chance <= self.speed + self.extra_spd:
                    # speed blitz
                    self.speed_blitz = False
                    interface.display_message(f"{self.name} speed is amazing! SPEED BLITZ!")
                    return True
            else: # keep going
                self.speed_blitz = True
        return False

    def rise_extra_atk(self, value):
        self.extra_atk += value

    def rise_extra_def(self, value):
        self.extra_def += value

    def rise_extra_spd(self, value):
        self.extra_spd += value

    def healing(self, heal):
        if self.actual_hp < self.max_hp:
            self.actual_hp = self.max_hp if self.actual_hp + heal >= self.max_hp else self.actual_hp + heal

    def generate_sp(self, sp):
        if self.actual_sp <= self.max_sp:
            self.actual_sp = self.max_sp if self.actual_sp + sp >= self.max_sp else self.actual_sp + sp

    def take_damage(self, dmg):
        self.actual_hp -= dmg
        if self.actual_hp <= 0:
            self.actual_hp = 0
            self.stats = False

    def load_infos(self, data):
        self.max_hp = data['hp']

        try:
            self.actual_hp = data['actual_hp']
        except KeyError:
            self.actual_hp = self.max_hp

        self.max_sp = data['sp']

        try:
            self.actual_sp = data['actual_sp']
        except KeyError:
            self.actual_sp = self.max_sp

        self.name = data['name']
        self.type = data['type']
        self.sex = data['sex']
        self.evolution = data['evolution']
        self.moves = data['moves']
        self.rarity = data['rarity']
        self.speed = data['attributes']['speed'] # max 10
        self.defense = data['attributes']['defense'] # max 10
        self.attack = data['attributes']['attack'] # max 10
        self.effects = []
        self.loaded_moves = []
        self.stats = True

    def get_data(self):
        return {
            "hp": self.max_hp,
            "sp": self.max_sp,
            "stats": self.stats,
            "name": self.name,
            "type": self.type,
            "sex": self.sex,
            "evolution": self.evolution,
            "rarity": self.rarity,
            "attributes": {
                "defense": self.defense,
                "speed": self.speed,
                "attack": self.attack,
            },
            "moves": self.moves,
        }

    def get_data_with_actual(self):
            return {
                "hp": self.max_hp,
                "sp": self.max_sp,
                "actual_hp": self.actual_hp,
                "actual_sp": self.actual_sp,
                "stats": self.stats,
                "name": self.name,
                "type": self.type,
                "sex": self.sex,
                "evolution": self.evolution,
                "rarity": self.rarity,
                "attributes": {
                    "defense": self.defense,
                    "speed": self.speed,
                    "attack": self.attack,
                },
                "moves": self.moves,
            }

    def load_move(self, move):
        self.loaded_moves.append(move)

    def add_effect(self, effect):
        self.effects.append(effect)

    def remove_effect(self, effect):
        self.effects.remove(effect)

    def clear_effects(self):
        self.effects = []
