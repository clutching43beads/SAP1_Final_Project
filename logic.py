import time
from set_data import set_state, set_global_state, write_history
from parser import run_command
from display import display_board
from gui import set_display, refresh
from utils import show_mines

def check_loss(state, global_state):
    """
    global_state - main state of game that must be preserved
    state - the main state variables of the game

    Checks if the player lost the game

    State means the state dictionary of current game 
    """
    if state["loose"]:

        if not state["gui"]:
            state["game_over"] = True
            print("You lost!")
            display_board(state, global_state["colorize"])

        if state["debug"] == False:
            show_mines(state)
    return 

def check_win(state, global_state):
    """
    global_state - main state of game that must be preserved
    state - the main state variables of the game

    Checks if all not mine cells have been revealed

    State means the state dictionary of current game

    The function returns "bool": True if the player won, in other ways False 
    """

    mines = state["mines"]
    opened_cells = state["opened"]

    total_cells = state["rows"] * state["cols"]
    safe_cells_count = total_cells - state["mines_count"]

    if len(opened_cells) + len(mines) == total_cells and safe_cells_count == len(opened_cells):
        if state["debug"] == False:
            show_mines(state)
        state["win"] = True
        if not state["gui"]:
            state["game_over"] = True
            display_board(state, global_state["colorize"])
            print("\nYou win! Win counts: ", global_state["wins"])
    

    return 

def new_game(global_state):
    """
    global_state - main state of game that must be preserved

    this func set all state as default to prepare for next game

    fisrt you can select game style (GUI or terminal)
    try was used to avoid problems with tkinter if it is 
    not installed , i had same problem , so to avoid 
    fatal error such NO SUCH MODULE <- from terminal got, i use 
    except and inform that there is no gui and change gui
    to trminal view

    second you can select (colorless or with colors)

    msg was made to separate board to cover almost
    all cols to cover all you need bool_add_extra
    """
    state = set_state()

    while True:
        gui = input("Do you want to use gui? (Y/N): ")
        if gui.strip().lower() == "y":
            try:
                import tkinter
                TKINTER = True
            except:
                TKINTER = False
            if TKINTER:
                state["gui"] = True
                state["root"] = set_display(state)
            else:
                print("Gui is unavailable! ")
            break
        elif gui.strip().lower() == "n":
            break
        else:
            print("Enter Y or N! ")

    if not state["gui"]:
        while True:
            colorize = input("Do you want to colorize the board? (Y/N): ")
            if colorize.lower() == "y":
                colorize = True
                break
            elif colorize.lower() == "n":
                colorize = False
                break
            else:
                print("Please Y or N or Enter! ") 
        global_state["colorize"] = colorize

        print()

        msg = "=" * int((state["cols"]) - 4)
        print(msg + " NEW GAME " + msg)

        print()

    return state

def results_review(global_state):
    """
    global_state - main state of game that must be preserved

    this func gives us information about our past
    games and best win result (result dont depent on
    difficult only time)

    in fisrt loop we find min time (with Win)
    and at the same time we print all history 
    partly or just can use *list

    then we find min time for best result and print it

    if there is no past games it will print error
    """
    while True:
        history = input("Do you want to check history? (Y/N): ")
        if history.lower() == "y":
            if global_state["history"]:
                win_list = []
                print()
                for history in global_state["history"]:
                    for element in history:
                        if element == "Win":
                            win_list.append(history)
                        print(element, end=", ")
                    print()
                print("\nWins count: ", global_state["wins"])

                if win_list:
                    min_time = float(win_list[0][2])
                    ret_win = win_list[0]
                    for win in win_list:
                        if float(win[2]) < float(min_time):
                            min_time = win[2]
                            ret_win = win
                    print("\nBest result: ", end="")
                    for ret in ret_win:
                        print(ret, end=" ")

                print()
                break
            else: 
                print("Here will be your history after game")
                break
        elif history.lower() == "n":
            break
        else:
            print("Please Y or N or Enter! ") 

def game_break(global_state, first_meet):
    """
    global_state - main state of game that must be preserved
    first_meet - parametr used to skip question if you just runed game(first time)

    this func ask if you wnat continue game or not
    """

    while True:
        if not first_meet:
            continue_ans = input("Do want to continue? (Y/N): ")
        else:
            return True
        if continue_ans.lower() == "n":
            write_history(global_state)
            return False
        elif continue_ans.lower() == "y":
            return True
        else:
            print("Please Y or N or Enter! ") 

def set_gui(state):
    """
    state - the main state variables of the game

    This func will called if we closed it by own (using x) <- window button
    after_cancel() used to avoid problem (invalid command name "some_id"func_name
    while executing ""some_idfunc_name) <-from terminal got with
    after() func due to mainloop is infinite loop
    but we must occure logic so after() helps
    us to occure logic and return to infitide 
    draw loop
    """
    state["game_over"] = True
    state["root"].after_cancel(state["after_id"])
    state["root"].destroy()
    state["gui"] = False

def play_game():
    """
    Main func of game that consist of all essential parts
    of programm
    1 set all data (state), (global_state)
    2 set time (start)
    3 if is gui you must press each button else write each command
    ------------------------------------------------------------
    (if is gui) you must check if you closed window by yourself
    by command protocol("WM_DELETE_WINDOW", func)
    sours of it tkinter descritptions 

    func in func needed for gui to after command
    ------------------------------------------------------------
    4 check for loss or win state
    5 print time elapsed
    6 check for history
    """
    global_state = set_global_state()

    results_review(global_state)
    if not game_break(global_state, True):
        return
    
    while True:
        state = new_game(global_state)

        while not state["game_over"]:
            def game_loop():
                # set proper time and stop it when you loose or win (gui)
                if state["first_move"]:

                    state["start_time"] = time.time()
                    state["timer_started"] = True

                if state["timer_started"]:

                    if not state["data_setted"]:
                        state["time_delta"] = str(round((time.time() - state["start_time"]), 1))
                else:

                    state["time_delta"] = 0

                # gui display
                if state["gui"]:

                    refresh(state, state["mines_count"] - len(state["flags"]))
                    state["after_id"] = state["root"].after(16, game_loop)
                    state["root"].protocol("WM_DELETE_WINDOW", lambda: set_gui(state))

                # terminal display
                if not state["gui"]:

                    display_board(state, global_state["colorize"])
                    print("\nflags left", state["mines_count"] - len(state["flags"]), end="")
                    text = input("\nEnter command: ")
                    run_command(text, state)

                # check state of win
                check_win(state, global_state)
                if state["win"]:
                    if not state["data_setted"]:
                        global_state["wins"] += 1
                        global_state["history"].append((state["difficulty"], "Win", str(state["time_delta"]), "sec"))
                        state["data_setted"] = True

                # check state of loose
                check_loss(state, global_state)
                if state["loose"]:
                    if not state["data_setted"]:
                        global_state["history"].append((state["difficulty"], "Loose", str(state["time_delta"]), "sec"))
                        state["data_setted"] = True

                if not state["gui"]:
                    print("=" * (state["cols"] * 2 + 2))

                if state["game_over"] and not state["gui"]:
                    print("Time passed: ", state["time_delta"], "sec")
                
            game_loop()

            if state["gui"]:
                state["root"].mainloop()

        results_review(global_state)
        if not game_break(global_state, False):
            break
