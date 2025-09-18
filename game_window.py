# game_window.py
import curses
import random

# ----------------------------
# Helper function to center text
# ----------------------------
def add_centered_text(win, y, text, attr=0):
    height, width = win.getmaxyx()
    x = max(0, width // 2 - len(text) // 2)
    try:
        win.addstr(y, x, text, attr)
    except curses.error:
        pass  # ignore out-of-bounds errors

# ----------------------------
# Map generation
# ----------------------------
def generate_map(rows, cols):
    """Generate a random map with different terrains."""
    tiles = ['.', '^', '~']  # plain, mountain, water
    return [[random.choice(tiles) for _ in range(cols)] for _ in range(rows)]

# ----------------------------
# Draw map in main window
# ----------------------------
def draw_map(win, map_grid, cursor_pos):
    win.erase()
    win.box()
    add_centered_text(win, 0, " MAIN GAME ")

    for y, row in enumerate(map_grid):
        for x, tile in enumerate(row):
            attr = curses.color_pair(0)
            if tile == '.':
                attr = curses.color_pair(1)  # green for plains
            elif tile == '^':
                attr = curses.color_pair(2)  # yellow for mountains
            elif tile == '~':
                attr = curses.color_pair(3)  # blue for water

            if (y, x) == cursor_pos:
                attr |= curses.A_REVERSE  # highlight cursor

            try:
                win.addstr(y + 2, x * 2 + 2, tile, attr)
            except curses.error:
                pass
    win.refresh()

# ----------------------------
# Main game window
# ----------------------------
def game_window(stdscr, kingdom_name=""):
    curses.curs_set(0)
    stdscr.clear()
    stdscr.refresh()

    # Initialize color pairs
    curses.start_color()
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)   # plains
    curses.init_pair(2, curses.COLOR_YELLOW, curses.COLOR_BLACK)  # mountains
    curses.init_pair(3, curses.COLOR_CYAN, curses.COLOR_BLACK)    # water
    curses.init_pair(4, curses.COLOR_WHITE, curses.COLOR_RED)     # focused border

    height, width = stdscr.getmaxyx()

    # Window sizes
    main_height = int(height * 0.6)
    main_width = int(width * 0.7)
    info_height = main_height
    info_width = width - main_width
    actions_height = height - main_height
    actions_width = main_width
    messages_height = actions_height
    messages_width = info_width

    # Create windows
    main_win = curses.newwin(main_height, main_width, 0, 0)
    info_win = curses.newwin(info_height, info_width, 0, main_width)
    actions_win = curses.newwin(actions_height, actions_width, main_height, 0)
    messages_win = curses.newwin(messages_height, messages_width, main_height, main_width)

    # Generate map
    map_rows = min(main_height - 4, 15)
    map_cols = min(main_width // 2 - 2, 30)
    map_grid = generate_map(map_rows, map_cols)
    cursor_pos = (0, 0)

    # Focus tracking
    windows = ['main', 'info', 'actions', 'messages']
    current_window_index = 0

    while True:
        # Draw borders with highlight for focused window
        for idx, win_name in enumerate(windows):
            win = locals()[f"{win_name}_win"]
            if idx == current_window_index:
                win.attron(curses.color_pair(4))
                win.box()
                win.attroff(curses.color_pair(4))
            else:
                win.box()

        # Titles
        add_centered_text(main_win, 0, " MAIN GAME ")
        add_centered_text(info_win, 0, " KINGDOM INFO ")
        add_centered_text(actions_win, 0, " ACTIONS ")
        add_centered_text(messages_win, 0, " MESSAGES ")

        # Main window: draw map
        draw_map(main_win, map_grid, cursor_pos)

        # Info window
        stats_lines = [
            f"Kingdom: {kingdom_name}",
            "Gold: 100",
            "Food: 50",
            "Population: 10",
            "Army: 5"
        ]
        info_win.erase()
        info_win.box()
        add_centered_text(info_win, 0, " KINGDOM INFO ")
        for i, line in enumerate(stats_lines):
            add_centered_text(info_win, 2 + i, line)

        # Actions window
        actions_lines = [
            "1. Build",
            "2. Recruit",
            "3. End Turn"
        ]
        actions_win.erase()
        actions_win.box()
        add_centered_text(actions_win, 0, " ACTIONS ")
        for i, line in enumerate(actions_lines):
            add_centered_text(actions_win, 2 + i, line)

        # Messages window
        messages_lines = [
            "Use arrow keys to move cursor on map.",
            "Tab to switch window focus."
        ]
        messages_win.erase()
        messages_win.box()
        add_centered_text(messages_win, 0, " MESSAGES ")
        for i, line in enumerate(messages_lines):
            add_centered_text(messages_win, 2 + i, line)

        # Refresh all
        main_win.refresh()
        info_win.refresh()
        actions_win.refresh()
        messages_win.refresh()

        # Handle user input
        key = stdscr.getch()

        # Window navigation
        if key == 9:  # Tab key
            current_window_index = (current_window_index + 1) % len(windows)
        elif key == 27:  # ESC key exits
            break

        # Cursor movement only in main window
        if windows[current_window_index] == 'main':
            y, x = cursor_pos
            if key == curses.KEY_UP and y > 0:
                cursor_pos = (y - 1, x)
            elif key == curses.KEY_DOWN and y < map_rows - 1:
                cursor_pos = (y + 1, x)
            elif key == curses.KEY_LEFT and x > 0:
                cursor_pos = (y, x - 1)
            elif key == curses.KEY_RIGHT and x < map_cols - 1:
                cursor_pos = (y, x + 1)
