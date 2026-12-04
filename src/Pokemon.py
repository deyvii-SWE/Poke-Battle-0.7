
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
        self.speed = 0
        self.defense = 0
        self.attack = 0

    def healing(self, heal):
        if self.actual_hp < self.max_hp:
            self.actual_hp += heal

    def generate_sp(self, sp):
        if self.actual_sp < self.max_sp:
            self.actual_sp += sp

    def take_damage(self, dmg):
        self.actual_hp -= dmg
        if self.actual_hp < 0:
            self.actual_hp = 0
            self.stats = False

    def reduce_sp(self, sp):
        self.actual_sp -= sp

    def load_infos(self, data):
        self.max_hp = data['hp']
        self.actual_hp = self.max_hp
        self.max_sp = data['sp']
        self.actual_sp = self.max_sp
        self.name = data['name']
        self.type = data['type']
        self.sex = data['sex']
        self.evolution = data['evolution']
        self.moves = data['moves']
        self.speed = data['attributes']['speed'] # max 10
        self.defense = data['attributes']['defense'] # max 10
        self.attack = data['attributes']['attack'] # max 10

    def load_move(self, move):
        self.loaded_moves.append(move)

    def add_effect(self, effect):
        self.effects.append(effect)

    def remove_effect(self, effect):
        self.effects.remove(effect)

    def clear_effects(self):
        self.effects = []
