THE MISSING FRIEND - Technical Documentation
Arsen Tolobekov | CSS 225 | November 25, 2026

1. CODE HOSTING
Planned GitHub repository: https://github.com/ArsenQW/the-missing-friend
Publication is pending. Upload all eight files individually to this repository
(or update this URL to the actual repository before submission).

2. EXTERNAL SERVICES
No external services, accounts, network access, or databases are required.
GitHub is used for distributing source code only.

3. LANGUAGES AND TECHNOLOGIES
Python 3; standard input/output, classes, lists, dictionaries, functions,
Boolean expressions, while loops, conditional statements and module imports.
No third-party packages or graphical interface are required.

4. SYSTEM REQUIREMENTS AND SUPPORTED APPLICATIONS
Python 3.9 or newer; macOS, Windows or Linux with an interactive terminal.
PyCharm, VS Code or a standard terminal can run the program.

5. CODING AND NAMING CONVENTIONS
Use snake_case for functions and variables, PascalCase for the Player class,
four spaces for indentation, and descriptive comments. Chapter modules use
chapter1.py through chapter5.py. Keep all files in the same directory.

6. BUILD, RUN AND DEPLOY
No compilation or package installation is necessary. Extract the ZIP or clone
/download the GitHub repository. Open a terminal in the extracted directory.
Run python3 maingame.py (macOS/Linux) or py maingame.py (Windows).
In PyCharm or VS Code, open the folder and run maingame.py.
To deploy, upload the unzipped source files and readme.txt to GitHub.

7. ARCHITECTURE AND FUNCTIONS
maingame.py: main() creates one Player object and uses a dictionary mapping
chapter numbers to functions. Each chapter returns the next chapter number
or None to stop. The same Player object is passed between chapters.
player.py: Player.__init__ creates an instance inventory list. add_item(item)
prevents duplicates; has_item(item) returns a Boolean; show_inventory() prints
items. The inventory persists across chapters during the current session.
chapter1.py: chapter1(player), call_friend(), talk_to_brother(), and
collect_items(player) introduce the story and collect the phone and flashlight.
chapter2.py: chapter2(player), follow_footprints(), take_other_path(), and
return_home() handle forest navigation.
chapter3.py: chapter3(player), look_under_rock(player), open_cabin(player),
and knock_on_door() handle the key and locked cabin.
chapter4.py: chapter4(player), read_note(), search_drawer(player), and
go_to_shed() handle clues and the map.
chapter5.py: chapter5(player), use_key_to_rescue(player), call_for_help(),
and walk_back_to_town() handle rescue and the winning ending. The local
rescued Boolean prevents leaving before the friend is safe.
There are no mutable global variables. Imports connect the modules.

8. STARTING AND PLAYING THE GAME
Start maingame.py. Enter a number from the current menu and press Enter.
Enter I to view inventory or Q to quit from any chapter. Invalid menu choices
are rejected. Find the key, open the cabin, investigate the note, go to the
shed, rescue the friend, and return to town. Progress is not saved on exit.
Example winning choices: 1, 2, 3, 4, 1, 1, 2, 1, 2, 3, 1, 3.

9. MAINTENANCE AND TROUBLESHOOTING
ModuleNotFoundError: keep all seven Python files in the same folder and run
maingame.py for the full game. Individual chapters can also run independently for testing. If python3 is not found,
install Python or select an installed interpreter in your IDE. If a menu
choice is rejected, enter one of the listed numbers, I or Q.
The game is intentionally text-based and does not require Tkinter.

10. INDEPENDENT CHAPTER TESTING
Each chapter includes an if __name__ == "__main__": guard.
Run python3 chapter1.py (or chapter2.py through chapter5.py) to test
that chapter with a fresh Player object. The returned chapter number
is printed. Enter Q to exit. These are manual test entry points.
For the full game and persistent inventory, run maingame.py.
