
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

    def healing(self, heal):
        self.actula_hp += heal

    def generate_sp(self, sp):
        self.actual_sp += sp

    def take_damage(self, dmg):
        self.actula_hp -= dmg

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
