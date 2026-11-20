from src.Interface import Interface
from src.Storage import Storage

# In the distance three towers shines. They are calling you, from the deep darkness, from the highest in the heaven and from far away in the horizons
# ["1. Let me be consumed by the darkness", "2. I want to walk through the heavens", "3. Behind the sun are hidden my secrets"]

interface = Interface()
storage = Storage()
storage.verify_folders()
storage.generate_player_data(data=False)