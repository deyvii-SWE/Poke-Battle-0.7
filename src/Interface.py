from textwrap import wrap

class Interface:
    def __init__(self):
        self.interface_size = 44

    # display functions
    def display_head_interface(self, increase_size_by = 0):
        print("+" + "-"*(self.interface_size+increase_size_by) + "+")
        print(f"| {'Poke Battle':^{(self.interface_size+increase_size_by)-2}} |")
        print("+" + "-"*(self.interface_size+increase_size_by) + "+")

    # i made it more flexible
    def display_option_menu(self, options, title = "", increase_size_by = 0):
        self.display_head_interface(increase_size_by)

        width = self.interface_size + increase_size_by

        # in case that we have an title
        if title:
            print(f"| {title:^{width-2}} |")
            print("+" + "-"*width + "+")

        print("| " + " "*(width-2 )+ " |")

        # show all options
        for option in options:
            print(f"| {option:<{(width)-2}} |")
        
        print("| " + " "*(width-2) + " |")
        print("+" + "-"*width + "+")
        print()

    def display_message(self, text, title = None):
        # divide text function
        def divide_text_in_lines(text):
            return wrap(
                text,
                width=self.interface_size - 2,
                break_long_words=True,
                break_on_hyphens=True
            )

        text_divided = divide_text_in_lines(text)

        self.display_head_interface()

        if title is not None:
            print(f"| {title:^{self.interface_size-2}} |")
            print("+" + "-"*self.interface_size + "+")


        print("| " + " "*(self.interface_size-2) + " |")

        for line in text_divided:
            print(f"| {line:^{self.interface_size-2}} |")

        print("| " + " "*(self.interface_size-2) + " |")
        print("+" + "-"*self.interface_size + "+")
        print()
        input("...")

    def display_battle_interface(self, enemy_bars, enemy_name, player_poke_bars, player_poke_name):
        self.display_bars(enemy_bars, enemy_name)
        print()
        print(f"{"- VS -":^{self.interface_size+14}}")
        print()
        self.display_bars(player_poke_bars, player_poke_name)
        print(f"| {"1. Moves | 2. Items | 3. More | 4. Run":^{self.interface_size+10}} |")
        print("+" + "-"*(self.interface_size+12) + "+")
        print()

    # to display hp and sp
    def display_bars(self, bars, pokemon_name):
        def calc_filled_empty(max_value, actual_value, bar_width):
            filled = round(actual_value / max_value * bar_width)
            empty = bar_width - filled

            return filled, empty

        bar_width = 22

        top = []
        titles = []
        values = []
        bottom = []
        for name, max_value, actual_value in bars:
            filled, empty = calc_filled_empty(max_value, actual_value, bar_width)

            top.append(" +" + "-"*(bar_width+2) + "+")
            titles.append(f" | {f'{name} | {actual_value}/{max_value}':^{bar_width}} |")
            values.append(" | " + "/" * filled + " " * empty + " |")
            bottom.append(" +" + "-"*(bar_width+2) + "+")

        print("+" + "-"*(self.interface_size+12) + "+")
        print(f"+ {f'{pokemon_name}':^{self.interface_size+10}} +")
        print("+" + "-"*(self.interface_size+12) + "+")
        print("   ".join(top))
        print("   ".join(titles))
        print("   ".join(values))
        print("   ".join(bottom))
        print("+" + "-"*(self.interface_size+12) + "+")

    # Flexible page interface (i want to keep it flexible to use it at the pokemon selection and item inventory selection)
    def display_page_interface(self, actual_page = 0, max_page = 0, page = None, view_only = False, delete_enabled = False):
        # calc the page counter
        def get_page_counter(actual_page, max_page):
            def verify_positions():
                # default values
                first_position = (
                    f"{actual_page - 1} <- (prev)"
                    if actual_page > 0 else " "
                )

                second_position = actual_page

                third_position = (
                    f"(next) -> {actual_page + 1}"
                    if actual_page < max_page else " "
                )

                return [first_position, second_position, third_position]

            page_counter = []

            # if actual page be different of 0 it gonna get a number less and a number more then the actual page to creates the counter
            if actual_page != 0:
                page_counter.extend(
                    range(
                        max(0, actual_page - 1),
                        min(max_page + 1, actual_page + 2)
                    )
                )
            else:
                # but if the max page is 1 just creates 2 numbers in the page coutner (0, 1)
                if max_page > 1:
                    page_counter.extend(range(0, 2))
                else:
                    # and finally if is just a page, just get this page
                    page_counter.append(actual_page)

            # verify position to get the correct values for the interface
            page_counter = verify_positions()
            return page_counter

        # gets the page counter
        page_counter = get_page_counter(actual_page, max_page)
        self.display_head_interface()
        print("| " + " "*(self.interface_size-2) + " |")

        # if page is empty will print a empty message
        if page:
            # runs throught the itens in page list
            for index, item in enumerate(page):
                print(f"| {f'{index}. Name: {item}':<{self.interface_size-2}} |")
        else:
            print(f"| {'EMPTY...':^{self.interface_size-2}} |")

        phrase = '(X) EXIT'
        
        if not view_only:
            phrase += ' | (S) SELECT'

        if delete_enabled:
            phrase += ' | (D) DELETE'
        
        print("| " + " "*(self.interface_size-2) + " |")
        print("+" + "-"*self.interface_size + "+")

        width = self.interface_size // 3

        print(
            f"| {page_counter[0]:<{width}}"
            f"{page_counter[1]:^{width}}"
            f"{page_counter[2]:>{width}} |"
        )
        
        print(f"| {phrase:^{self.interface_size-2}} |")

        print("+" + "-"*self.interface_size + "+")