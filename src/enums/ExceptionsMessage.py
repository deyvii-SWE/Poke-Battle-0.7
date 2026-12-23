from enum import Enum

class Messages(Enum):
    EXCEPTION = "Some error has ocurred in the process..."
    INVALID = "Invalid option..."
    EMPTY_FOLDER = "The folder are empty..."
    INVALID_PAGE = "The page dont exist or is empty..."
    FILE_DELETED = "The file has been deleted..."
    FILE_NOT_FOUND = "File was not found..."
    MORE_POKEMONS_THEN_EXCPECTED = "Some error ocurred, and the pokemon choosed is invalid... (Sorry, but the battle needs to stop)"
    EMPTY_POKEMON = "Some error ocurred with the pokemon!"
    POKEMON_ALREADY_SELECTED = "Pokemon already was selected!"