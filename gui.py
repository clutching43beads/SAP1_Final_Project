import utils
import globaldata

"""
    ALL funcs that use tkinter has own import tkiner to 
    avoid issues if you have not this lib
"""

def set_display(state):
    """
    state - the main state variables of the game
    
    set all essential data for window
    1 create window (root)
    2 give title
    3 set size (colsxrows)
    4 set all buttons
    5 make it resizable
    """
    import tkinter
    root = tkinter.Tk()
    root.title(globaldata.TITLE)
    rows = state["rows"]
    cols = state["cols"]

    if state["rows"] > 10:
        geometry_size = str(cols*40) + "x" + str(rows*40 + 120)
        set_buttons(root, state, 1)
    else:
        geometry_size = str(cols*50) + "x" + str(rows*50 + 150)
        set_buttons(root, state, 2)

    root.geometry(geometry_size)
    root.resizable(False, False)

    return root

def set_buttons(root, state, size_offset):
    """
    state - the main state variables of the game
    root - window of thhe game (gui)
    size_offset - optional size of buttons and distance between them

    this func set all buttons and join it to root window
    we are creating dict of buttons to give args to funcs
    lambda func is needed because command= takes name of func
    not call of func (func and func() is not same) so i
    prefered sintax like lambda: func(args)

    first of all we add Tool buttons, then cell buttons
    and place by its position
    """
    import tkinter
    rows = state["rows"]
    cols = state["cols"]
    button_dict = {}

    size = globaldata.SIZES[size_offset]

    if cols % 2 == 0:
        x_pos_const_buttons = ((cols/2)*size - size)
    else:
        x_pos_const_buttons = (((cols - 2)/2)*size)

    # flag mode button
    button = tkinter.Button(root, text="F", command=lambda: utils.set_flag_mode(state))
    button.place(x=x_pos_const_buttons - size, y=size, width=size, height=size)
    button_dict["F"] = button

    # time button
    button = tkinter.Button(root, text="0")
    button.place(x=x_pos_const_buttons, y=size, width=(size * 2), height=size)
    button_dict["T"] = button

    # debug mode button
    button = tkinter.Button(root, text="D", command=lambda: utils.show_mines(state))
    button.place(x=x_pos_const_buttons +  2*size, y=size, width=size, height=size)
    button_dict["D"] = button

    # mines left button
    button = tkinter.Button(root, text="Mines left: 0")
    button.place(x=x_pos_const_buttons - size, y=0, width=(size * 4), height=size)
    button_dict["M"] = button

    # end button
    button = tkinter.Button(root, text="", command=lambda: close_display(state))
    button.place(x=x_pos_const_buttons - size, y=(2 * size), width=(size * 4), height=size)
    button_dict["E"] = button


    for i in range(rows):
        for j in range(cols):
            button = tkinter.Button(root, text=globaldata.CLOSED_MINE_SMB, command=lambda r=i, c=j: utils.choose_func((r, c), state), bg="#808080")
            button_dict[(i, j)] = button
            button.place(x=(size * j), y=(size * i + globaldata.OFFSET[size_offset]), width=size, height=size)

    state["buttons"] = button_dict

def refresh(state, mines_left=0):
    """
    state - the main state variables of the game
    mines_left - (mines_count - flags_count), how many mines left if all flags are correct

    works like refresh_board() func
    first function clears all board (to avoid issues with flag remove)
    then sets mines: if debug is on – "@"; if not – "#"
    then sets opened cells ("#")
    after all, sets the flag cell ("F")
    fired is not working due to closing window (fix method add time.sleep(t))

    if flag_mode is on then the button of F will be like Ḟ, same for debug_mode.

    symbols are gotten from UBUNTU symbols prog

    colors were gotten from examples of tkinder fg and bg parameters
    """
    opened_cells = state["opened"]
    adjecents = state["adjecents"]
    flag_cells = state["flags"]
    mines = state["mines"]
    button_dict = state["buttons"]
    time_delta = state["time_delta"]     

    if state["win"]:
        state["root"].title(globaldata.TITLE + " WIN")    
    elif state["loose"]:        
        state["root"].title(globaldata.TITLE + " LOOSE")

    if state["data_setted"]:
        button_dict["E"].config(text="Press to exit: ")
    button_dict["M"].config(text=("Mines left: " + str(mines_left)))
    button_dict["T"].config(text=str(time_delta))

    if state["flag_mode"]:
        button_dict["F"].config(text="Ḟ")
    else:
        button_dict["F"].config(text="F")

    for i in range(state["rows"]):
        for j in range(state["cols"]):
            button_dict[(i, j)].config(text="#", bg=globaldata.GRAY_GUI)

    if state["debug"]:
        button_dict["D"].config(text="Ď")
        if mines == set():
            state["debug"] = False
        for mine in mines:
            button_dict[(mine[0], mine[1])].config(text=globaldata.DEBUG_MINE_SMB, fg=globaldata.RED_GUI)
    else:
        button_dict["D"].config(text="D")
        for mine in mines:
            button_dict[(mine[0], mine[1])].config(text=globaldata.CLOSED_MINE_SMB,fg=globaldata.BLACK_GUI)

    for cell in opened_cells:
        for (cell_adj, adj) in adjecents:
            if cell == cell_adj:
                if adj == 0:
                    button_dict[(cell[0], cell[1])].config(text="", bg="white")
                else:
                    button_dict[(cell[0], cell[1])].config(text=str(adj), bg=globaldata.COLORS_TKINTER[adj])

    for flag in flag_cells:
        flag_on_mine = False
        if state["debug"]:
            for mine in mines:
                if mine == flag:
                    # if flag on mine in will be colored like flag
                    flag_on_mine = True
                    button_dict[(flag[0], flag[1])].config(text=globaldata.DEBUG_MINE_SMB, bg=globaldata.YELLOW_GUI)
        if not flag_on_mine:
            button_dict[(flag[0], flag[1])].config(text="F", bg=globaldata.YELLOW_GUI)

    if state["fired"]:
        button_dict[(state["fired"][0], state["fired"][1])].config(text=globaldata.FIRED,  fg=globaldata.RED_GUI)

def close_display(state):
    """
    state - the main state variables of the game

    this function will be called if we close the window ourselves (by clicking the "x" button).

    if current data is added in history, the button will be active,
    so if user presses the button, the window will be closed and after() func will be canceled to avoid errors

    if the game is not won or lost this command will not work 
    """
    if state["data_setted"]:
        state["game_over"] = True
        state["root"].after_cancel(state["after_id"])
        state["root"].destroy()
        state["gui"] = False