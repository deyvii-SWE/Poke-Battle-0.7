from src.Interface import Interface

# In the distance three towers shines. They are calling you, from the deep darkness, from the highest in the heaven and from far away in the horizons
# ["1. Let me be consumed by the darkness", "2. I want to walk through the heavens", "3. Behind the sun are hidden my secrets"]

interface = Interface()
interface.display_option_menu(["1. Let me be consumed by the darkness", "2. I want to walk through the heavens", "3. Behind the sun are hidden my secrets"])
interface.display_message("In the distance three towers shines. They are calling you, from the deep darkness, from the highest in the heaven and from far away in the horizons")

bars = [
    ('Health', 50, 35),
    ('SP', 30, 10)
]

interface.display_bars(bars)