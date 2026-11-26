# Arsen Tolobekov
# November 25, 2026
# Final Project - The Missing Friend
# Chapter 4: Inside the Cabin
# This module contains functions for the chapter's story actions.

def read_note():
    print("The note says your friend went to the shed behind the cabin.")


def search_drawer(player):
    player.add_item("map")
    print("You find a map inside the drawer.")


def go_to_shed():
    print("You leave the cabin and walk to the shed.")


def chapter4(player):
    print("\nChapter 4 - Inside the Cabin")
    print("The cabin is dark. There is a note on the table and a drawer.")
    while True:
        print("\n1. Read the note")
        print("2. Search the drawer")
        print("3. Go to the shed")
        print("4. Leave the cabin")
        choice = input("Choose an action (I = inventory, Q = quit): ").strip().lower()
        if choice == "i":
            player.show_inventory()
            continue
        if choice == "q":
            return None
        if choice == "1":
            read_note()
        elif choice == "2":
            search_drawer(player)
        elif choice == "3":
            go_to_shed()
            return 5
        elif choice == "4":
            print("You go back outside the cabin.")
            return 3
        else:
            print("Please choose 1, 2, 3, or 4.")


# Run this chapter independently for manual testing.
if __name__ == "__main__":
    from player import Player

    test_player = Player()
    next_chapter = chapter4(test_player)
    print("Chapter test finished. Next chapter:", next_chapter)
