# rooms

A lightweight Python engine for building text-based adventure games with rooms, paths, and game-over states.

## Installation

```bash
pip install rooms
```

## Quick Start

Here is a simple example showing how to create rooms, set up game-over messages, and run the game loop:

```python
from rooms import Room, Death, Engine

# 1. Set up game-over quips
death = Death()
death.add_quips([
    "You fell into a pit!",
    "Better luck next time."
])

# 2. Create rooms and connect them with paths
entrance = Room("Entrance", "You are at a dark cave entrance. Go 'north' or 'east'?")
treasure = Room("Treasure Room", "You found the gold! You win!")

entrance.add_paths({
    "north": treasure,
    "east": death
})

# 3. Start the game
game = Engine(entrance, death)
game.play()
```

## Features

- **`Room`**: Define locations with names, descriptions, and directional paths.
- **`Death`**: Store a list of randomized game-over messages.
- **`Engine`**: Run the main input and movement loop automatically.
- **Custom Exceptions**: Built-in `GameError` hierarchy for invalid paths, starting rooms, and player actions.

## Error Handling

You can import and catch custom errors directly from `rooms`:

```python
from rooms import GameError, InvalidPathError, InvalidStartRoomError, InvalidActionError
```

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
