class Player:
    def __init__(self, name=""):
        self.name = name
        self.level = 0
        self.exp = 0
        self.pokemons = []
        self.pokemons_inBattle = []
        self.items = []
        self.runs = 0
        self.arcade = 0
        self.exp_limit = 500
        self.new_pokemon = False

    def load_player(self, data):
        self.name = data['name']
        self.level = data['level']
        self.exp = data['exp']
        self.pokemons = data['pokemons']
        self.runs = data['runs']
        self.arcade = data['arcade']
        self.exp_limit = self.level * 500

    def unload_player(self):
        self.name = ""
        self.level = 0
        self.exp = 0
        self.pokemons = []
        self.runs = 0
        self.arcade = 0
        self.exp_limit = 500
        self.pokemons_inBattle = []
        self.items = []
        self.new_pokemon = False

    def isloaded(self):
        return self.name != ""

    # add & increase functions
    def increase_arcade(self):
        self.arcade += 1

    def set_runs(self, n):
        self.runs = n

    def increase_exp(self, exp):
        self.exp += exp
        leveled_up = False
    
        while self.exp >= self.exp_limit:
            self.level += 1
            self.exp -= self.exp_limit
            self.exp_limit = self.level * 500
            leveled_up = True
    
            if self.level % 5 == 0:
                self.new_pokemon = True
    
        return leveled_up

    def add_pokemon(self, pokemon_data):
        self.pokemons.append(pokemon_data)

    def add_pokemon_inBattle(self, pokemon):
        self.pokemons_inBattle.append(pokemon)

    def use_item(self, item):
        for name in item:
            if item[name] > 0:
                item[name] -= 1

                if item[name] <= 0:
                    self.items.remove(item)

    def add_item(self, item, quantity):
        player_item = next(
            (entry for entry in self.items if item in entry),
            None
        )

        if player_item:
            player_item[item] += quantity
        else:
            self.items.append({item: quantity})

    def remove_pokemon_inBattle(self, pokemon):
        if pokemon in self.pokemons_inBattle:
            self.pokemons_inBattle.remove(pokemon)

    def delete_all_items(self):
        self.items.clear()

    def delete_all_pokemons_inBattle(self):
        self.pokemons_inBattle.clear()