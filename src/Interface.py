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

        # in case that we have an title
        if title != "":
            print(f"| {f'{title}':^{(self.interface_size+increase_size_by)-2}} |")
            print("+" + "-"*(self.interface_size+increase_size_by) + "+")

        print("| " + " "*((self.interface_size+increase_size_by)-2) + " |")

        # show all options
        for option in options:
            print(f"| {f'{option}':<{(self.interface_size+increase_size_by)-2}} |")
        
        print("| " + " "*((self.interface_size+increase_size_by)-2) + " |")
        print("+" + "-"*(self.interface_size+increase_size_by) + "+")
        print()

    def display_message(self, text, title = None):
        # divide text function
        def divide_text_in_lines(text):
            # creating variables
            text = text.split(" ")
            text_divided = []
            line = []
            temp = 0

            # read every word in the text
            for word in text:
                # the temporary variable plus the word lenght, for the spaces, if the line are not empty sum it plus 1
                temp += len(word) + (1 if line else 0)

                # if the temp is less then interface size - 2
                if temp <= self.interface_size-2:
                    # add the word to the line
                    line.append(word)
                else:
                    # else append a copy of line in the text_divided
                    text_divided.append(line.copy())
                    # 0 into the temporary variable, clear the line and append the word, and sum the temp
                    temp = 0
                    line = []
                    line.append(word)
                    temp += len(word)

            # after all this, if the line is not empty add to the text_divided
            if line:
                text_divided.append(line)

            # return the list
            return text_divided

        text_divided = divide_text_in_lines(text)

        self.display_head_interface()

        if title is not None:
            print(f"| {title:^{self.interface_size-2}} |")
            print("+" + "-"*self.interface_size + "+")


        print("| " + " "*(self.interface_size-2) + " |")

        for line in text_divided:
            phrase = ""
            for word in line:
                phrase = " ".join(line)
            print(f"| {phrase:^{self.interface_size-2}} |")

        print("| " + " "*(self.interface_size-2) + " |")
        print("+" + "-"*self.interface_size + "+")
        print()
        input("...")

    def display_battle_interface(self, enemie_bars, enemie_name, player_poke_bars, player_poke_name):
        self.display_bars(enemie_bars, enemie_name)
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
    def display_page_interface(self, actual_page = 0, max_page = 0, page = "", view_only = False, delete_enabled = False):
        # calc the page counter
        def get_page_counter(actual_page, max_page):
            def verify_positions(page_counter, max_page):
                # default values
                first_position = 0
                second_position = 0
                third_position = 0

                # if the page counter be more then 2 get the prev number of actual_page
                if len(page_counter) > 2:
                    first_position = f"{actual_page - 1} <- (prev)"
                else:
                    first_position = " "

                second_position = actual_page

                # if the page counter be more or equals to the max_page get the next number of actual_page
                if int(actual_page + 1) <= max_page:
                    third_position = f"(next) -> {actual_page + 1}"
                else:
                    third_position = " "

                return [first_position, second_position, third_position]

            page_counter = []

            # if actual page be different of 0 it gonna get a number less and a number more then the actual page to creates the counter
            if actual_page != 0:
                page_counter.extend(range(actual_page - 1, actual_page + 2))
            else:
                # but if the max page is 1 just creates 2 numbers in the page coutner (0, 1)
                if max_page > 1:
                    page_counter.extend(range(0, 2))
                else:
                    # and finally if is just a page, just get this page
                    page_counter.append(actual_page)

            # verify position to get the correct values for the interface
            page_counter = verify_positions(page_counter, max_page)
            return page_counter

        # gets the page counter
        page_counter = get_page_counter(actual_page, max_page)
        self.display_head_interface()
        print("| " + " "*(self.interface_size-2) + " |")

        # if page is empty will print a empty message
        if page != "":
            # runs throught the itens in page list
            for item in page:
                print(f"| {f'{page.index(item)}. Name: {item}':<{self.interface_size-2}} |")
        else:
            print(f"| {'EMPTY...':^{self.interface_size-2}} |")

        phrase = '(X) EXIT'
        
        if not view_only:
            phrase += ' | (S) SELECT'

        if delete_enabled:
            phrase += ' | (D) DELETE'
        
        print("| " + " "*(self.interface_size-2) + " |")
        print("+" + "-"*self.interface_size + "+")
        print(f"| {f'{page_counter[0]}':<{((self.interface_size/3))}}{f'{page_counter[1]}':^{(self.interface_size/3)}}{f'{page_counter[2]}':>{(self.interface_size/3)}} |")
        
        print(f"| {phrase:^{self.interface_size-2}} |")

        print("+" + "-"*self.interface_size + "+")