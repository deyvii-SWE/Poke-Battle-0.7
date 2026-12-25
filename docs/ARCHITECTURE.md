# 🏗️ About the Code

This project was quite different from my previous ones. The way I approached its development changed as the project grew.

As I started realizing how large Poke-Battle was becoming, I understood that keeping everything in a single place would make the code increasingly difficult to maintain.

That was when I decided to separate the project into different modules, each with its own responsibilities.

## 📂 Module Organization

I decided to create separate Python files for the main parts of the project. Below is an overview of what each module is responsible for:

**Battle.py**

Handles the battle system and its related logic, including damage calculation, victory conditions, move execution, turn management, and Pokémon loading during battles.

**Interface.py**

Contains the game's interface-related functions, including messages, option menus, and the general terminal layout.

**Utils.py**

Contains reusable helper functions that simplify the code and avoid unnecessary repetition. Some examples include option selection, list formatting, random Pokémon selection, and terminal spacing.

**Storage.py**

Responsible for data management. It handles retrieving Pokémon and player data, updating information, and deleting saved data.

**PokeDataSet.py**

This module works as the game's central data repository.

I haven't learned database management yet, but I needed a way to organize all the Pokémon, moves, and other game information. Instead of creating a large number of separate JSON files, I decided to keep these definitions centralized in one Python module.

**ExceptionsMessages.py**

Centralizes error and warning messages. This makes maintenance easier because changing a message in one place automatically updates every part of the project that uses it.

## 🧩 Main Classes

Besides the modules above, the project also has two main classes that handle important parts of the game's logic:

**Player.py**

Responsible for managing player data. The Player class loads the player's saved information and handles temporary changes during gameplay before they are written to the official player JSON save file.

**Pokemon.py**

Handles Pokémon-related logic, including HP and SP calculations, move management, attributes, and status effects. It centralizes much of the behavior associated with individual Pokémon.
