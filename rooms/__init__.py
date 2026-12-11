from random import choice
from textwrap import dedent

class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.paths = {}
    def go(self, direction):
        return self.paths.get(direction, None)
    def add_paths(self, paths):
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
        self.current_room = start_room
        self.death = death

    def play(self):
        while True:
            print(dedent(self.current_room.description))

            if not self.current_room.paths:
                break

            action = input("> ").strip().lower()
            next_scene = self.current_room.go(action)

            if next_scene == self.death:
                print(self.death.trigger())
                break
            elif next_scene is None:
                print("Enter a valid action.")
            else:
                self.current_room = next_scene
