ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

TITLE = "MINESWEEPER"

FILE = "data/history.csv"

NO_CELL_COMMANDS = ("D", "H", "Q", "HINT")
CELL_COMMANDS = ("R", "F")

FIRED = "x"
FLAG_SMB = "$"
OPENED_CELL_SMB = "-"
CLOSED_MINE_SMB = "#"
DEBUG_MINE_SMB = "@"

DIFFICULTES = {
    "E": [9, 9, 10, "Easy"],
    "M": [12, 12, 25, "Medium"],
    "H": [16, 16, 40, "Hard"]
}

YELLOW_GUI = "#FFFF00"
GRAY_GUI = "#808080"
RED_GUI = "#FF0000"
BLACK_GUI = "#000000"

COLORS_TKINTER = {
    1: "#0000FF",  # Blue
    2: "#008000",  # Green
    3: "#FF0000",  # Red
    4: "#800080",  # Purple
    5: "#800000",  # Maroon
    6: "#00FFFF",  # Cyan
    7: "#000000",  # Black
    8: "#808080"   # Gray
}

RED= "\033[31m"
BLUE = "\033[34m"
BLACK = "\033[30m"

COLORS = {
    1: "\033[34m",
    2: "\033[32m",
    3: "\033[33m",
    4: "\033[35m",
    5: "\033[31m",
    6: "\033[36m",
    7: "\033[30m",
    8: "\033[90m"
}

SIZES = {
    1: 40,
    2: 50
}

OFFSET = {
    1: 120,
    2: 150
}