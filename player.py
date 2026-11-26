# Arsen Tolobekov
# November 25, 2026
# Final Project - Player class and inventory management.

class Player:
    def __init__(self):
        # Each player starts with an empty inventory.
        self.inventory = []

    def add_item(self, item):
        # Prevent duplicate items when revisiting a chapter.
        if item not in self.inventory:
            self.inventory.append(item)

    def has_item(self, item):
        # Return a Boolean indicating whether the item is available.
        return item in self.inventory

    def show_inventory(self):
        # Display collected items without changing the game state.
        print("Inventory: " + (", ".join(self.inventory) or "Empty"))
