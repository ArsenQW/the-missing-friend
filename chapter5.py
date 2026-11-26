# Arsen Tolobekov
# November 25, 2026
# Final Project - The Missing Friend
# Chapter 5: Finding My Friend
# This module contains functions for the chapter's story actions.

def use_key_to_rescue(player):
    if player.has_item("key"):
        print("You unlock the shed and free your friend!")
        return True
    print("You do not have the key. You need to call for help.")
    return False


def call_for_help():
    print("You call for help. Someone arrives and opens the stuck door.")
    print("Your friend is safe!")


def walk_back_to_town():
    print("You and your friend walk back to town together.")
    print("You win! The Missing Friend has been found.")


def chapter5(player):
    print("\nChapter 5 - Finding My Friend")
    print("Your friend is trapped inside the shed behind the cabin.")
    rescued = False
    while True:
        print("\n1. Use the key to free your friend")
        print("2. Call for help")
        print("3. Walk back to town together")
        choice = input("Choose an action (I = inventory, Q = quit): ").strip().lower()
        if choice == "i":
            player.show_inventory()
            continue
        if choice == "q":
            return None
        if choice == "1":
            rescued = use_key_to_rescue(player) or rescued
        elif choice == "2":
            call_for_help()
            rescued = True
        elif choice == "3":
            if rescued:
                walk_back_to_town()
                return None
            print("You must rescue your friend before leaving.")
        else:
            print("Please choose 1, 2, or 3.")


# Run this chapter independently for manual testing.
if __name__ == "__main__":
    from player import Player

    test_player = Player()
    next_chapter = chapter5(test_player)
    print("Chapter test finished. Next chapter:", next_chapter)
