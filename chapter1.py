# Arsen Tolobekov
# November 25, 2026
# Final Project - The Missing Friend
# Chapter 1: The Missing Friend
# This module contains functions for the chapter's story actions.

def call_friend():
    print("You call your friend, but there is no answer.")


def talk_to_brother():
    print("Your brother says your friend went to the old cabin.")


def collect_items(player):
    # Keep track of items without adding duplicates.
    for item in ["flashlight", "phone"]:
        player.add_item(item)
    print("You take your flashlight and phone.")


def chapter1(player):
    print("\nChapter 1 - The Missing Friend")
    print("At home, you read a message from your friend about an old cabin.")
    print("Your friend has stopped answering.")
    while True:
        print("\n1. Call friend")
        print("2. Talk to brother")
        print("3. Take flashlight and phone")
        print("4. Go to forest")
        choice = input("Choose an action (I = inventory, Q = quit): ").strip().lower()
        if choice == "i":
            player.show_inventory()
            continue
        if choice == "q":
            return None
        if choice == "1":
            call_friend()
        elif choice == "2":
            talk_to_brother()
        elif choice == "3":
            collect_items(player)
        elif choice == "4":
            print("You go to the forest.")
            return 2
        else:
            print("Please choose 1, 2, 3, or 4.")


# Run this chapter independently for manual testing.
if __name__ == "__main__":
    from player import Player

    test_player = Player()
    next_chapter = chapter1(test_player)
    print("Chapter test finished. Next chapter:", next_chapter)
