# Arsen Tolobekov
# November 25, 2026
# Final Project - The Missing Friend
# Chapter 2: The Forest Path
# This module contains functions for the chapter's story actions.

def follow_footprints():
    print("You follow the footprints toward the old cabin.")


def take_other_path():
    print("You get lost on the other path and return to the forest crossing.")


def return_home():
    print("You decide to return home for now.")


def chapter2(player):
    print("\nChapter 2 - The Forest Path")
    print("The forest is quiet. You see two paths and some footprints.")
    while True:
        print("\n1. Follow footprints")
        print("2. Take the other path")
        print("3. Go back home")
        choice = input("Choose an action (I = inventory, Q = quit): ").strip().lower()
        if choice == "i":
            player.show_inventory()
            continue
        if choice == "q":
            return None
        if choice == "1":
            follow_footprints()
            return 3
        elif choice == "2":
            take_other_path()
        elif choice == "3":
            return_home()
            return 1
        else:
            print("Please choose 1, 2, or 3.")


# Run this chapter independently for manual testing.
if __name__ == "__main__":
    from player import Player

    test_player = Player()
    next_chapter = chapter2(test_player)
    print("Chapter test finished. Next chapter:", next_chapter)
