# Arsen Tolobekov
# November 25, 2026
# Final project: main entry point and chapter navigation.

from player import Player
from chapter1 import chapter1
from chapter2 import chapter2
from chapter3 import chapter3
from chapter4 import chapter4
from chapter5 import chapter5


def main():
    player = Player()
    chapters = {1: chapter1, 2: chapter2, 3: chapter3,
                4: chapter4, 5: chapter5}
    current_chapter = 1
    print("Welcome to The Missing Friend!")
    while current_chapter is not None:
        current_chapter = chapters[current_chapter](player)
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
