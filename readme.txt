THE MISSING FRIEND - Technical Documentation
Arsen Tolobekov | CSS 225 | November 25, 2026
National Louis University

**1. CODE HOSTING**

GitHub repository: https://github.com/ArsenQW/the-missing-friend

The complete source code and technical documentation are hosted in a public GitHub repository. Developers can download or clone the repository to run, review, and maintain the game.

**2. EXTERNAL SERVICES**

No external services, accounts, network access, or databases are required to run the game. GitHub is used only for hosting and distributing the source code and technical documentation.

**3. LANGUAGES AND TECHNOLOGIES**

The game is developed using Python 3 and includes the following programming concepts:

- Object-oriented programming and classes
- Functions and arguments
- Lists and dictionaries
- Boolean expressions
- While loops
- Conditional statements
- Module imports
- User input and output
- Inventory management

No third-party packages or graphical user interface are required.

**4. SYSTEM REQUIREMENTS AND SUPPORTED APPLICATIONS**

Minimum system requirements:

- Python 3.9 or newer
- macOS, Windows, or Linux
- An interactive terminal or Python-compatible IDE

Supported applications:

- PyCharm
- Visual Studio Code
- Standard Terminal or Command Prompt

The game is text-based and does not require specialized hardware or additional software libraries.

**5. CODING AND NAMING CONVENTIONS**

The project follows standard Python coding conventions:

- snake_case for function and variable names.
- PascalCase for the Player class.
- Four spaces for indentation.
- Descriptive function and variable names.
- Comments explaining important blocks of code.
- Separate Python files for each chapter.

Chapter modules are named chapter1.py through chapter5.py. All project files must remain in the same directory to ensure that module imports work correctly.

**6. BUILD, RUN, AND DEPLOY**

No compilation or additional package installation is necessary.

To run the program:

1. Download and extract the ZIP file, or clone or download the GitHub repository.
2. Open the project directory in a terminal or supported IDE.
3. Run the main game file.

For macOS and Linux:

python3 maingame.py

For Windows:

py maingame.py

In PyCharm or Visual Studio Code, open the project folder, select maingame.py, and run the program.

To deploy an updated version, upload the updated Python source files and readme.txt to the GitHub repository.

**7. ARCHITECTURE AND FUNCTIONS**

The project uses a modular architecture consisting of seven Python files and one technical documentation file.

maingame.py

The main file controls the execution of the game. The main() function creates a Player object and uses a dictionary to associate chapter numbers with chapter functions.

Each chapter returns the next chapter number or None to terminate the game. This structure allows the player to move forward or return to previous chapters based on their decisions. The same Player object is passed between chapters to maintain inventory.

player.py

This file contains the Player class, which manages the player's inventory.

- Player.__init__(): Initializes the player's inventory list.
- add_item(item): Adds an item and prevents duplicate items.
- has_item(item): Checks whether an item exists in the inventory and returns a Boolean value.
- show_inventory(): Displays the player's collected items.

The inventory remains available throughout the current game session.

chapter1.py - The Missing Friend

Introduces the story and allows the player to investigate the disappearance of their friend.

Functions:

- chapter1(player)
- call_friend()
- talk_to_brother()
- collect_items(player)

The player can collect a phone and flashlight before entering the forest.

chapter2.py - The Forest Path

Allows the player to explore the forest, follow footprints, or return home.

Functions:

- chapter2(player)
- follow_footprints()
- take_other_path()
- return_home()

chapter3.py - The Old Cabin

Allows the player to investigate the cabin, find a key, and unlock the door.

Functions:

- chapter3(player)
- look_under_rock(player)
- open_cabin(player)
- knock_on_door()

chapter4.py - Inside the Cabin

Allows the player to investigate clues, discover a map, and travel to the shed.

Functions:

- chapter4(player)
- read_note()
- search_drawer(player)
- go_to_shed()

chapter5.py - Finding My Friend

Allows the player to rescue their missing friend and complete the adventure.

Functions:

- chapter5(player)
- use_key_to_rescue(player)
- call_for_help()
- walk_back_to_town()

A local Boolean variable named rescued prevents the player from completing the game before rescuing their friend.

The program does not use mutable global variables. Information is shared between chapters through function arguments, return values, and the Player object.

**8. STARTING AND PLAYING THE GAME**

To begin the adventure, run maingame.py.

The game displays a story and a menu of available choices. The player enters the number corresponding to their preferred action and presses Enter.

Additional commands:

- I: Display the player's inventory.
- Q: Quit the game.

Invalid menu choices are rejected, allowing the player to enter another choice.

The main objective is to investigate the disappearance, explore the forest, find the cabin key, discover clues, locate the missing friend, rescue them, and return safely to town.

Example winning sequence:

1, 2, 3, 4, 1, 1, 2, 1, 2, 3, 1, 3.

Game progress and inventory are maintained during the current session but are not saved after exiting the program.

**9. MAINTENANCE AND TROUBLESHOOTING**

ModuleNotFoundError:

Ensure that all seven Python files are located in the same directory. Run maingame.py to start the complete game.

Python interpreter not configured:

Install Python or select an existing Python interpreter in the IDE settings.

Invalid menu input:

Enter one of the displayed menu numbers, I to display inventory, or Q to quit.

Game navigation issues:

Review the return values of the chapter functions and the chapter dictionary in maingame.py.

Inventory issues:

Review the Player class in player.py and ensure that the same Player object is passed between chapters.

The game is intentionally text-based and does not require Tkinter or other graphical libraries.

**10. INDEPENDENT CHAPTER TESTING**

Each chapter includes the following Python execution guard:

if __name__ == "__main__":

This allows developers to execute and test individual chapters without starting the entire game.

For example:

python3 chapter1.py

The same method can be used to test chapter2.py through chapter5.py.

Each independent chapter test creates a fresh Player object and displays the returned chapter number. Enter Q to exit the chapter.

These execution guards provide manual testing entry points for individual modules. For complete gameplay testing with shared inventory and chapter navigation, run maingame.py.

**11. FINAL PROJECT IMPROVEMENTS**

The final version incorporates feedback received from Dr. Antonio Tovar during Milestone 3.

The following improvements were implemented:

- Added a dedicated maingame.py file.
- Implemented forward and backward chapter navigation.
- Added independent execution guards to all five chapter modules.
- Implemented a Player class for inventory management.
- Included technical documentation and troubleshooting instructions.
- Published the complete project on GitHub.

These improvements make the game more modular, maintainable, and easier for other developers to understand and test.

END OF TECHNICAL DOCUMENTATION
