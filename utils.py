from set_data import place_mines

def show_mines(state):
    """
    state - the main state variables of the game

    Func is called when debug mode is on
    if user calls it twise, it will set debug mode off and mines will be hidden again
    """
    if not state["debug"]:
        state["debug"] = True
    else:
        state["debug"] = False

def count_adjacent(mines, neighbours):
    '''
    mines - coordinates of mines
    neighbours - list of coordinates of neighbours

    Counts the number of mines among the neighbouring cells of a cell
    '''
    adjacent=0
    for mine in mines:
        for neighbour in neighbours:
            if neighbour==mine:
                adjacent+=1
    return adjacent

def compute_numbers(mines, rows, cols):
    compute_list = []
    '''
    

    Calculates the number of neighbouring mines for every safe cell on the board
    and its number of neighbouring mines
    '''

    for i in range(rows):
        for j in range(cols):
            neighbours_list = neighbours(i, j, rows, cols)
            adjacent = count_adjacent(mines, neighbours_list)
            if (i ,j) not in mines:
                compute_list.append([(i, j), adjacent])
    '''             
    We exclude mine positions because we only need to calculate and store numbers
    for safe cells ((i, j) not in mines)*
    '''
    return compute_list

def neighbours(row, col, rows, cols):
    '''
    row - coordinate of y
    col - coordinate of x
    rows - count of rows (y)
    cols - counts of cols (x)

    Returns a list of all valid neighbouring cells of a given cell;
    We check the cells in the 3x3 area and append them to the list,
    the current cell is excluded because it is not its neighbour
    '''
    neighbours_list=[]

    for r in range(row-1, row+2):
        for c in range(col-1, col+2):
            if (r,c)!=(row,col):
                neighbours_list.append((r,c))
    
    neighbours1=neighbours_list[:]
    '''
    We remove coordinates that are outside the board boundaries
    '''
    for i in neighbours_list: 
        if i[0]>=rows or i[1]>=cols or i[0]<0 or i[1]<0:
            neighbours1.remove(i)
            
    return neighbours1

def set_flag_mode(state):
    """
    state - the main state variables of the game

    needed for gui mod to set flags or open cells
    """
    if state["flag_mode"]:
        state["flag_mode"] = False
    else:
        state["flag_mode"] = True

def choose_func(cell, state):
    """
    state - game main states
    cell - coordinate of choosen cell

    This func is needed for gui mod to reveal and flag if you select proper(F/R) state in gui
    if could be callen from GUI F button
    """
    if state["flag_mode"]:
        toggle_flag(cell ,state)
    else:
        reveal(cell, state)

def reveal(cell, state):
    """
    state - the main state variables of the game
    cell - coordinate of choosen cell

    This func is oppening closed cells
    it check wether cell if flag or mine or opened already

    if cells was not opened yet it set all essential data
    like mines, adjecants, safe zones

    stack is needed to open neighbour cells 
    stack_visited needed to dont open cell again
    also visited is needed to avoid infinite loop

    if adj is 0 you will add it to stack and open all neighbours
    """
    mines = state["mines"]
    opened_cells = state["opened"]
    flag_cells = state["flags"]
    adjecent_cells = state["adjecents"]
    rows = state["rows"]
    cols = state["cols"]

    if cell[0] >= rows or cell[1] >= cols or cell[0] < 0 or cell[1] < 0:
        return

    if cell in flag_cells:
        return 

    if cell in mines:
        state["fired"] = cell
        state["loose"] = True
        return 

    if cell in opened_cells:
        return -1

    if not adjecent_cells:
        if state["first_move"]:
            nb_mines = state["mines_count"]
            save_zone = [cell]
            save_zone.extend(neighbours(cell[0], cell[1], rows, cols))
            mines = place_mines(rows, cols, nb_mines, save_zone)
            adjecent_cells = compute_numbers(mines, rows, cols)
            state["first_move"] = False
            state["mines"] = mines
            state["adjecents"] = adjecent_cells

    stack = [cell]
    stack_visited = []

    while stack:
        current = stack.pop()
        stack_visited.append(current)

        if current in mines or current in opened_cells:
            continue

        if current in flag_cells:
            continue

        num = 0
        for adjecent in adjecent_cells:
            if current == adjecent[0]:
                num = adjecent[1]
                break

        opened_cells.add(current)

        if num == 0:
            for neighbour in neighbours(current[0], current[1], rows, cols):
                if neighbour not in stack_visited and neighbour not in opened_cells:
                    stack.append(neighbour)
    # recurcive 
    # for adjecent in adjecent_cells:
    #     if cell == adjecent[0]:
    #         opened_cell = (cell, adjecent[1])
    #         opened_cells.add(opened_cell)
                
    #         if adjecent[1] == 0:
    #             for neighbour in neighbours(cell[0], cell[1], rows, cols):
    #                 for adjecent in adjecent_cells:
    #                     if neighbour == adjecent[0]:
    #                         if (neighbour, adjecent[1]) not in opened_cells:
    #                             reveal(neighbour, state)
    #                         else:
    #                             continue

def toggle_flag(cell, state):
    """
    cell - coordinate of choosen cell
    state - the main state variables of the game

    When this func is called first it set flag and could be displayed
    when same cell given it remove flag and it don't display as flag anymore

    flags contains 2 parametrs -> (coordinates, is_on_mine)
    coordinates contain 2 parametrs too -> (rows, cols)

    """
    flag_cells = state["flags"]
    opened_cells = state["opened"]

    for open_cell in opened_cells:
        if open_cell == cell:
            if not state["gui"]:
                print("This cell was already opened")
            return
        
    not_removed = True

    if cell in flag_cells:
        flag_cells = list(flag_cells)
        flag_cells.remove(cell)
        not_removed = False
        state["flags"] = set(flag_cells)

    if not_removed:
        flag_cell = cell
        flag_cells.add(flag_cell)

def hint(state):
    """
    state - the main state variables of the game

    This func help to find location of mine
    it check opened cells for better result
    and check if it is on flag to realy help you
    """
    rows = state["rows"]
    cols = state["cols"]
    mines = state["mines"]
    opened_cells = state["opened"]
    flag_cells = state["flags"]

    for open_cell in opened_cells:
        for neighbour in neighbours(open_cell[0], open_cell[1], rows, cols):
            for mine in mines:
                if mine == neighbour:
                    if not mine in flag_cells:
                        return mine

    return None
