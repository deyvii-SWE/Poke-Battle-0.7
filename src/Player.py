class Player:
    def __init__(self, name=""):
        self.name = name
        self.level = 0
        self.exp = 0
        self.pokemons = []
        self.items = []
        self.runs = 0

    def load_player(self, data):
        self.name = data['name']
        self.level = data['level']
        self.exp = data['exp']
        self.pokemons = data['pokemons']
        # self.items = data['items']
        self.runs = data['runs']
        self.arcade = data['arcade']

    def isloaded(self):
        return self.name != ""

    # add & increase functions
    def increase_arcade(self):
        self.arcade += 1

    def increase_runs(self):
        self.runs += 1

    def increase_exp(self, exp):
        self.exp += exp

    def increase_level(self):
        self.level += 1
        self.exp = 0

    def add_pokemon(self, pokemon_data):
        self.pokemons.append(pokemon_data)

    def add_item(self, item):
        self.items.append(item)