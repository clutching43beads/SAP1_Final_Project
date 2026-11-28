import globaldata

def refresh_board(state):
    """
    state - the main state variables of the game

    This func sets each cell's proper symbol 
    (opened cells and mines (if debug is on), flags, flags on mines)
    """
    board = state["board"]
    opened_cells = state["opened"]
    adjecents = state["adjecents"]
    flag_cells = state["flags"]
    mines = state["mines"]
    rows = state["rows"]
    cols = state["cols"]

    for i in range(cols):
        for j in range(rows):
            board[j][i] = globaldata.CLOSED_MINE_SMB

    if state["debug"]:
        if mines == set():
            print("please select initial value to debug")
            state["debug"] = False
        for mine in mines:
            board[mine[0]][mine[1]] = globaldata.DEBUG_MINE_SMB

    else:
        for mine in mines:
            board[mine[0]][mine[1]] = globaldata.CLOSED_MINE_SMB

    for cell in opened_cells:
        for (cell_adj, adj) in adjecents:
            if cell == cell_adj:
                if adj == 0:
                    board[cell[0]][cell[1]] = globaldata.OPENED_CELL_SMB
                else:
                    board[cell[0]][cell[1]] = adj

    for flag in flag_cells:
        flag_on_mine = False
        if state["debug"]:
            for mine in mines:
                if mine == flag:
                    # if flag on mine in will be colored like flag
                    flag_on_mine = True
                    board[flag[0]][flag[1]] = globaldata.DEBUG_MINE_SMB

        if not flag_on_mine:
            board[flag[0]][flag[1]] = globaldata.FLAG_SMB

    if state["fired"]:
        board[state["fired"][0]][state["fired"][1]] = globaldata.FIRED

    return
    
def display_board(state, colorize):
    """
    state - the main state variables of the game
    colorize - a parameter that gives information about the board display mode (colorless/colorized)

    This func shows the board and adds numeric and alphabetic chars for easy coordination
    we get each line of the board and print each socket of line

    we use " " between chars for a good view

    for rows greater than 9 it can cause offset so we use additional_space for rows less than 10.

    example:
    
    without additional " ":
        __ABCD
        1_####
        2_####
        ...
        10_####
        
    with additional " ":
        ___ABCD
        1__####
        2__####
        ...
        10_####

    """
    refresh_board(state)
    rows = state["rows"]
    cols = state["cols"]
    board = state["board"]

    print()

    additional_space = False
    if rows >= 10:
        additional_space = True

    if additional_space:
        print("   ", end="")
    else:
        print("  ", end="")
    for i in range(cols):
        print(globaldata.ALPHA[i], end=" ")

    if not colorize:
        display_board_monochrome(board, additional_space)
    else:
        mines = state["mines"]
        opened_cells = state["opened"]
        debug = state["debug"]
        flag_cells = state["flags"]
        adjecents = state["adjecents"]
        display_board_colorize(board, additional_space, opened_cells, adjecents, flag_cells, debug, mines)

def display_board_monochrome(board, additional_space):
    """
    board - list of lists (matrix) that contains symbols of the game
    additional_space - if rows are greater than 9, it evaluates to True (for better view)

    This func displays the entire board with rows and columns
    by using 2 for loops

    we add the numeric labels to each row for good coordination
    for rows greater than 9 it can cause offset so we use additional_space for rows less than 10.
    """
    numeric_count = 1
    for line in board:
        print("")
        print(numeric_count, end=" ")
        if additional_space and numeric_count < 10:
            print(" ", end="")
        for cell in line:
            print(cell, end=" ")
        numeric_count += 1
    print("")

def display_board_colorize(board, additional_space, opened_cells, adjecents, flag_cells, debug, mines):
    """
    board - list of lists (matrix) that contains symbols of the game
    additional_space - if rows are greater than 9, it evaluates to True
    others - states of cells

    Regardless of whether monochrome mode is enabled, the program checks the state of each cell (open, mine, has neighboring mines, flagged) and assigns the appropriate color.
    """
    numeric_count = 1
    row = 0
    for line in board:
        print("")
        print(numeric_count, end=" ")
        if additional_space and numeric_count < 10:
            print(" ", end="")

        col = 0
        for cell in line:
            if (row, col) in opened_cells:
                # get adj from refreshed board not adjcenent tuple
                adj = board[row][col]
                if adj == "-":
                    print(cell, end=" ")
                else:
                    print(globaldata.COLORS[adj] + str(cell) + "\033[0m", end=" ")
            elif (row, col) in flag_cells:
                print(globaldata.BLUE + cell + "\033[0m", end=" ")
            elif debug:
                if (row, col) in mines:
                    print(globaldata.RED + cell + "\033[0m", end=" ")
                else:
                    print(globaldata.BLACK + cell + "\033[0m", end=" ")
            else:
                print(globaldata.BLACK + cell + "\033[0m", end=" ")
            col += 1
        row += 1
        numeric_count += 1
    print("")
