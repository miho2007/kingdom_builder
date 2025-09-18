# main_menu.py
import curses

def main_menu(stdscr):
    curses.curs_set(0)        # hide cursor
    stdscr.keypad(True)       # enable arrow keys

    options = ["Start Game", "Exit"]
    current_index = 0

    while True:
        stdscr.clear()
        height, width = stdscr.getmaxyx()

        # Draw menu centered
        for i, option in enumerate(options):
            x = width // 2 - len(option) // 2
            y = height // 2 - len(options)//2 + i
            if i == current_index:
                stdscr.addstr(y, x, option, curses.A_REVERSE)
            else:
                stdscr.addstr(y, x, option)

        stdscr.refresh()

        key = stdscr.getch()
        if key == curses.KEY_UP:
            current_index = (current_index - 1) % len(options)
        elif key == curses.KEY_DOWN:
            current_index = (current_index + 1) % len(options)
        elif key in [10, 13]:  # Enter key
            return current_index  # return the selected index
