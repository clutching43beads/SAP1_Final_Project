import random
import globaldata

def choose_level():
    '''
    Asks the difficulty level from the user until user makes a mistake;
    Then assigns values in accordanse with the selected level;
    In case of mistake prints the error message and resets the question;
    Then asks the user to input a string seed and makes the seed an integer;
    Returns the number of rows, columns and mines respectively to the level and the seed.
    '''    
    
    while True:
        level = input("Difficulty level (Easy - E, Medium - M, Hard - H, Custom - C): ")
        if level.strip().lower() == "e":
            rows, cols, n_mines, difficulty = globaldata.DIFFICULTES["E"]
            break

        elif level.strip().lower() == "m":
            rows, cols, n_mines, difficulty = globaldata.DIFFICULTES["M"]
            break

        elif level.strip().lower() == "h":
            rows, cols, n_mines, difficulty = globaldata.DIFFICULTES["H"]
            break

        elif level.strip().lower() == "c":
            custom = False
            while True:
                rows = input("Enter rows: ").strip()
                cols = input("Enter cols: ").strip()
                n_mines = input("Enter mine count: ").strip()
                if rows.isdigit() and cols.isdigit() and n_mines.isdigit():
                    rows = int(rows)
                    cols = int(cols)
                    n_mines = int(n_mines)        
                    if 20 >= rows >= 5 and 20 >= cols >= 5:
                        if n_mines <= 0:
                            print("Poor amount of mines! ")
                        elif 0.25 < (n_mines) / (rows * cols) or (n_mines) / (rows * cols) <= 0:
                            print("Invalid amount of mines! ")
                        else:
                            difficulty = f"{rows}x{cols} mines: {n_mines}"
                            custom = True
                            break
                    else:
                        print("Rows or cols out of range! ")
                else:
                    print("Enter valid data! ")

                while True:
                    change_diff = input("Do you want select another difficulty?(Y/N) ")
                    if change_diff.lower() == "y":
                        change_diff = True
                        break
                    elif change_diff.lower() == "n":
                        change_diff = False
                        break
                    else:
                        print("Enter Y or N! ")

                if change_diff:
                    break
            if custom:
                break
        else:
            print("Error. Please, choose the level from 4 given")
            continue
    
    seed = input("Choose a seed to retry this game next time, or refuse with a string: ").strip()
    if seed.isdigit():
        seed = int(seed)
    else:
        seed = None

    return [rows, cols, n_mines, seed, difficulty]

def create_board(rows, cols):
    '''
    rows - count of rows (y)
    cols - counts of cols (x)

    Creates the board with rows and columns according to the chosen level of difficulty that setted up as easy by default;
    Returns board, the list
    
    ["1"] * n = ["1", "1", ...(n)]

    '''
    board = [["#"]*cols for i in range(1, rows+1)]
    return board

def place_mines(rows, cols, n_mines, safe_cells):
    '''
    rows - count of rows (y)
    cols - counts of cols (x)
    n_mines - count of mines
    safe_cells - list of coordinates of safe zone(mines couldn't appear there)

    Takes game parameters particularly the number of mines and gives a set of mines' coordinates represented as tuples (x,y) and places all around the board;
    Excludes all coordinates that were added in the set and coordinates of the safe cells (the fist revealed cell and its neighbours);
    Returns mines, the set of tuples
    '''
    mines = set()
    '''we need to add safe_cell coordinates after revealing the first cell'''
    while len(mines) != n_mines:
        a = random.randint(0, rows - 1)
        b = random.randint(0, cols - 1)
        if (a, b) in safe_cells:
            continue
        elif (a, b) in mines:
            continue
        else:
            mines.add((a,b))
    return mines

def set_state():
    """
    Function sets optional parametrs and join it to -state- dict;
    State contains the number of rows, cols, mines, wins; board (list in list), set of mines, set of opened cells, set of flags,
    list of adjacents, list of game records, boolean debug, boolean game_over, boolean first_move, boolean loose etc;
    Returns state

    # for clear view state was written like that instead of state = {"rows": rows, "cols": cols...}
    """

    state = {}

    rows, cols, nb_mines, seed, difficulty = choose_level()

    # new game main information
    state["rows"] = rows
    state["cols"] = cols
    state["mines_count"] = nb_mines
    state["seed"] = seed
    state["difficulty"] = difficulty

    board = create_board(rows, cols)

    # matrix of game board
    state["board"] = board

    # cell properities
    state["root"] = None
    state["buttons"] = {}
    state["mines"] = set()
    state["opened"] = set()
    state["flags"] = set()
    state["adjecents"] = list()
    state["fired"] = None

    # mod states
    state["flag_mode"] = False
    state["debug"] = False
    state["gui"] = False

    # game states
    state["first_move"] = True
    state["data_setted"] = False #for proper gui end
    state["game_over"] = False
    state["loose"] = False
    state["win"] = False

    # time 
    state["timer_started"] = False
    state["time_delta"] = 0
    state["start_time"] = 0

    # gui data
    state["after_id"] = None

    if state["seed"]:
        random.seed(state["seed"])

    return state

def set_global_state():
    """
    set_global_states needed to avoid adding extra parametrs in set_state func,
    global_state neede to keep protected data from refreshing when you loose win or quit
    """

    global_state = {}

    global_state["wins"] = 0
    global_state["history"] = []
    global_state["colorize"] = False

    read_history(global_state)

    return global_state

def write_history(global_state):
    """
    global_state - main state of game that must be preserved

    this func write all history in file 
    hitory is list like [difficulty, win/loose, time, sec]
    in each history after all att /n to avoid missmatch
    """
    data = open(globaldata.FILE, "w")
    for history in global_state["history"]:
        data.write(",".join(history) + "\n")
    data.close()
    return

def read_history(global_state):
    """
    try if there is such if not create 
    else read each history line by spitting /n
    then find Win count in each iteration
    """
    try:
        data = open(globaldata.FILE, "r")
        info = data.read()
        if info != "":
            for dat in info.split("\n"):
                if dat == "":
                    continue
                global_state["history"].append(list(dat.split(",")))
                if dat.split(",")[1] == "Win":
                        global_state["wins"] += 1
    except:
        data = open("data/history.csv", "w")
    data.close()
    return
