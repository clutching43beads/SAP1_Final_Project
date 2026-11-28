from utils import toggle_flag, reveal, show_mines, hint
import globaldata

def parse_cell(cell_list, rows, cols):
    """
    Turn a cell name like 'C4' into (row, col) indexes.

    Parameters:
    cell_text (str): cell name like 'C4'.
    rows (int): row count on the board.
    cols (int): column count on the board.

    Returns:
    tuple or None: (row, col) indexes or None if input is bad.
    """

    if len(cell_list) <= 0:
        return None

    args = []

    for arg in cell_list:
        if len(arg) < 2:
            args.append(((None, None), "Invalid arg: " + arg))
            continue

        col_letter = arg[0]
        row_text = arg[1:]

        col_found = False
        col_index = 0
        for col in globaldata.ALPHA:
            if col == col_letter:
                 col_found = True
                 break
            col_index += 1

        if arg[1] == "0":
            args.append(((None, None), "Row can not start with 0: : " + row_text))
            continue

        if not col_found:
            args.append(((None, None), "Invalid column: " + col_letter))
            continue

        if not row_text.isdigit():
            args.append(((None, None), "Row must be digit: " + row_text))
            continue

        if col_index >= cols:
            args.append(((None, None), "Col is out of range: " + col_letter))
            continue

        row_number = int(row_text)
        if row_number < 1 or row_number > rows:
            args.append(((None, None), "Row is out of range: " + row_text))
            continue

        row_index = row_number - 1

        args.append(((row_index, col_index), None))

    return args


def parse_command(text, rows, cols):
    """
    Read player input and return (command, cell) or (None, None).

    Parameters:
    text (str): text typed by the player.
    rows (int): row count on the board.
    cols (int): column count on the board.

    Returns:
        tuple: (command, cell) when valid, otherwise (None, None).
    """
    cleaned = text.strip().upper()
    if not cleaned:
        return (None, None)

    parts = cleaned.split()
    command = parts[0]

    if command in globaldata.NO_CELL_COMMANDS:
        if len(parts) == 1:
            return (command, None)
        return (None, "That command don't need cell! ")

    if command in globaldata.CELL_COMMANDS:
        parsed = parse_cell(parts[1:], rows, cols)
        if parsed:
            return (command, parsed)
        return (None, "This command needs cell! ")
    
    return (None, None)


def run_command(text, state):
    """
    text - text that was entered after question
    state - the main state variables of the game

    run command calls parse command to convert information
    and find issies in commands 

    function is calling another functions is  command and its args are good written 
    else print error
    """
    cols = state["cols"]
    rows = state["rows"]
    mines = state["mines"]

    if text.strip() == "":
        return

    converted = parse_command(text, rows, cols)

    if converted[0] == None:
        if not converted[1]:
            print("No such command")
        elif converted[1]:
            print(converted[1])
        return

    if converted[0] == "R":
        if state["first_move"]:
            if len(converted[1]) > 1:
                print("Multy choise can lead to instant loose! ")
                return
        for arg in converted[1]:
            if not state["loose"]:
                if arg[1]:
                    print(arg[1])
                    continue
                if reveal(arg[0], state) == -1:
                    row = arg[0][0] + 1
                    col = globaldata.ALPHA[arg[0][1]]
                    print("Cell was already opened: ", col, row)


    elif converted[0] == "F":
        for arg in converted[1]:
            if arg[1]:
                print(arg[1])
                continue
            toggle_flag(arg[0], state)

    elif converted[0] == "D":
        if mines:
            show_mines(state)
        else:
            print("Start a game to enable debug mode")

    elif converted[0] == "HINT":
        tip = hint(state)
        if tip:
            row = tip[0] + 1
            col = globaldata.ALPHA[tip[1]]
            print("Mine is here: ", col, row)
        else:
            if len(state["mines"]) != 0 and len(state["mines"]) == len(state["flags"]):
                print("All flags are correct no need to call hint")
            else:
                print("Open some cell to hint!")

    elif converted[0] == "H":
        print("Commands:")
        print("  R <cell> - reveal a cell (example: R E5)")
        print("  F <cell> - put or remove a flag (example: F C3)")
        print("  D        - debug mode: show all mines")
        print("  H        - show help")
        print("  Q        - quit the game")
        print("  HINT     - help with near mine")

        print("States of the cell:")
        print('  "#" – closed cell (grey)')
        print('  "-" – opened safe cell (white)')
        print('  "@" – a mine (debug mode; red)')
        print('  "$" – a flaged cell (blue)')
        print('  "x" – a fired mine (yellow)')
        print('  "@" _ a flaged mine in debug (blue)')
        
    elif converted[0] == "Q":
        state["game_over"] = True
        