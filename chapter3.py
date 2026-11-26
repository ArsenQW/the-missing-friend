# Arsen Tolobekov
# November 25, 2026
# Final Project - The Missing Friend
# Chapter 3: The Old Cabin
# This module contains functions for the chapter's story actions.

def look_under_rock(player):
    player.add_item("key")
    print("You find a key under a rock near the cabin.")


def open_cabin(player):
    if player.has_item("key"):
        print("You use the key to open the cabin door.")
        return True
    print("The door is locked. Look for a key first.")
    return False


def knock_on_door():
    print("You knock on the door, but nobody answers.")


def chapter3(player):
    print("\nChapter 3 - The Old Cabin")
    print("The door is locked, and you hear a sound inside.")
    while True:
        print("\n1. Look under the rock")
        print("2. Use the key to open the door")
        print("3. Knock on the door")
        print("4. Return to forest")
        choice = input("Choose an action (I = inventory, Q = quit): ").strip().lower()
        if choice == "i":
            player.show_inventory()
            continue
        if choice == "q":
            return None
        if choice == "1":
            look_under_rock(player)
        elif choice == "2":
            if open_cabin(player):
                return 4
        elif choice == "3":
            knock_on_door()
        elif choice == "4":
            print("You return to the forest.")
            return 2
        else:
            print("Please choose 1, 2, 3, or 4.")


# Run this chapter independently for manual testing.
if __name__ == "__main__":
    from player import Player

    test_player = Player()
    next_chapter = chapter3(test_player)
    print("Chapter test finished. Next chapter:", next_chapter)
