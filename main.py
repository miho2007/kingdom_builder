import curses
from loading_screen import show_loading_screen
from main_menu import main_menu
from game_window import game_window  # import your game window

def input_kingdom_name(stdscr, prompt="Enter your kingdom name: "):
    """Prompt the player to enter the kingdom name inside a simple input box."""
    curses.curs_set(1)  # show cursor
    curses.echo()       # show typed characters

    height, width = stdscr.getmaxyx()
    x = width // 2 - len(prompt) // 2
    y = height // 2

    stdscr.addstr(y, x, prompt)
    stdscr.refresh()

    # Move cursor after prompt
    stdscr.move(y, x + len(prompt))

    # Read input (max 20 characters)
    kingdom_name = stdscr.getstr(y, x + len(prompt), 20).decode("utf-8")

    curses.noecho()  # stop showing typed characters
    curses.curs_set(0)  # hide cursor
    return kingdom_name

def main(stdscr):
    # 1️⃣ Show loading screen
    show_loading_screen(stdscr)

    # 2️⃣ Show main menu
    choice = main_menu(stdscr)

    # 3️⃣ Exit if user chose Exit
    if choice == 1:
        return  # exits curses.wrapper cleanly

    # 4️⃣ Prompt for kingdom name
    kingdom_name = input_kingdom_name(stdscr)

    # 5️⃣ Launch the main game window and pass kingdom_name
    game_window(stdscr, kingdom_name)

if __name__ == "__main__":
    curses.wrapper(main)
