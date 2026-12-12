from random import choice
from textwrap import dedent

class GameError(Exception):
    pass

class InvalidPathError(GameError):
    """Raised when a path destination or command is invalid."""
    pass

class InvalidStartRoomError(GameError):
    """Raised when the engine is initialized with an invalid starting room."""
    pass

class InvalidActionError(GameError):
    """Raised when the player enters an unrecognized command."""
    pass

class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.paths = {}
    def go(self, direction):
        if direction not in self.paths:
            raise InvalidActionError(f"'{direction}' is not a valid action.")
        return self.paths.get(direction, None)
    def add_paths(self, paths):
        if not isinstance(paths, dict):
            raise InvalidPathError("Paths must be provided as a dictionary.")
        for direction, destination in paths.items():
            if not isinstance(destination, (Room, Death)):
                raise InvalidPathError(f"Destination for '{direction}' must be a Room or Death instance.")
        self.paths.update(paths)

class Death:
    def __init__(self):
        self.quips = []
    def add_quips(self, quips):
        self.quips.extend(quips)
    def trigger(self):
        if not self.quips:
            return "Game over."
        return choice(self.quips)

class Engine:
    def __init__(self, start_room, death):
        if not isinstance(start_room, Room):
            raise InvalidStartRoomError("start_room must be a Room instance.")
        if not isinstance(death, Death):
            raise GameError("death must be a Death instance.")
        self.current_room = start_room
        self.death = death

    def play(self):
        while True:
            print(dedent(self.current_room.description))

            if not self.current_room.paths:
                break

            action = input("> ").strip().lower()
            try:
                next_scene = self.current_room.go(action)
            except InvalidActionError:
                print("Enter a valid action.")
                continue
            if next_scene == self.death:
                print(self.death.trigger())
                break
            elif next_scene is None:
                print("Enter a valid action.")
            else:
                self.current_room = next_scene
