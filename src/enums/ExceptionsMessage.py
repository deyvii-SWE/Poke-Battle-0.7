from enum import Enum

class Messages(Enum):
    EXCEPTION = "An error occurred during the process..."
    INVALID = "Invalid option..."
    EMPTY_FOLDER = "The folder is empty..."
    INVALID_PAGE = "The page does not exist or is empty..."
    FILE_DELETED = "The file has been deleted..."
    FILE_NOT_FOUND = "The file was not found..."
    MORE_POKEMONS_THAN_EXPECTED = "An unexpected Pokémon was selected. The battle must stop."
    EMPTY_POKEMON = "An error occurred while loading the Pokémon!"
    POKEMON_ALREADY_SELECTED = "This Pokémon has already been selected!"
    CHAPTER_NOT_AVAILABLE = "This chapter is not available yet!"
    NOT_ENOUGH_SP = "Not enough SP!"