# 🧠 Design Decisions

This document explains some of the main decisions I made during the development of Poke-Battle, including architectural choices, technologies, code organization, and the reasoning behind the project itself.

## 📐 Code Structure and Readability

One of my main goals was to make the code as clear and readable as possible.

I wanted each function to have a specific responsibility, avoiding unnecessary operations and keeping the logic straightforward.

For example, if a function needs to retrieve a Pokémon belonging to the player, it should look directly into the player's data instead of searching through the entire dataset.

Since the player must already be loaded to access their Pokémon, there is no reason to search the global dataset again. The information is already available in the player's saved data.

Small decisions like this help avoid unnecessary operations and make the code easier to understand.

## 🐍 Why Python?

I chose Python because it was a good fit for this project and allowed me to implement everything I needed without unnecessary complexity.

Another important reason was practice. Python is my main programming language, and I wanted to improve my skills by building something larger than my previous projects.

Working on Poke-Battle gave me the opportunity to explore classes, modularization, data management, error handling, and more complex game logic.

## 💾 Data Management

For now, I decided to use `PokeDataSet.py` as the central repository for the game's data instead of implementing a database.

I haven't studied database management yet, but I needed a practical solution to organize Pokémon, moves, and other game information.

This approach allowed me to keep developing the project while focusing on the concepts I was currently learning.

As I mentioned in the Architecture documentation, separating responsibilities also makes the project easier to read, modify, debug, and test.

## ⚙️ Project Architecture

During development, I gradually separated the game's responsibilities into different modules and classes.

My intention was to make `PokeBattle.py` as lightweight as possible.

Currently, the main file still contains the settings functionality, but my final goal is to make `PokeBattle.py` act only as the game's entry point, responsible for starting the application while the other modules handle the actual logic.

This structure makes the project easier to maintain and leaves room for future improvements.

## 📖 Story and Creative Direction

I wanted to do something different with the game's story.

Poke-Battle became an opportunity to experiment with one of my own lore concepts for a potential game or RPG. I wanted to see how that story would work when placed inside an actual playable experience.

I ended up enjoying the process much more than I expected, and it became an important part of the project.

## 🎯 Personal Goals and Learning Experience

My main objective isn't necessarily to become a game developer.

I see projects like Poke-Battle as opportunities to understand the software development workflow more deeply.

Building something of this scale forces me to face real programming problems instead of only practicing isolated concepts. It challenges my logical thinking, exposes weaknesses in my code, and gives me the opportunity to understand and correct my own mistakes.

More importantly, it allows me to turn what I'm learning into something concrete.

Poke-Battle is not just a game project. It is also a record of my progress as a programmer, and I intend to keep improving it as I learn more.
