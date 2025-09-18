# loading_screen.py
import curses
import time

def show_loading_screen(stdscr):
    curses.curs_set(0)  # hide cursor
    stdscr.clear()

    # Your big message
    message = "WELCOME TO KINGDOM BUILDER"

    # Get terminal size
    height, width = stdscr.getmaxyx()

    # Center message
    x = width // 2 - len(message) // 2
    y = height // 2 - 1

    stdscr.addstr(y, x, message, curses.A_BOLD)

    # Loading bar parameters
    bar_width = 30
    bar_y = y + 2
    bar_x = width // 2 - bar_width // 2

    stdscr.addstr(bar_y, bar_x - 1, "[" + " " * bar_width + "]")
    stdscr.refresh()

    for i in range(bar_width):
        stdscr.addstr(bar_y, bar_x + i, "█")
        stdscr.refresh()
        time.sleep(0.05)

    stdscr.clear()
    stdscr.refresh()
    
