import etat
from level_filename import level_filename
from read_level import read_level

def load_level():

    start_level = read_level(level_filename(etat.current_level))

    etat.grid = []
    etat.boxes = []
    etat.targets = []
    etat.player = None

    etat.height = len(start_level)
    etat.width = len(start_level[0])

    for y in range(etat.height):
        row = []

        for x in range(etat.width):
            symbol = start_level[y][x]

            if symbol == "#":
                row.append("#")
            else:
                row.append(" ")

            if symbol == "@":
                etat.player = [x, y]

            elif symbol == "$":
                etat.boxes.append([x, y])

            elif symbol == ".":
                etat.targets.append([x, y])

            elif symbol == "*":
                etat.boxes.append([x, y])
                etat.targets.append([x, y])

            elif symbol == "+":
                etat.player = [x, y]
                etat.targets.append([x, y])

        etat.grid.append(row)
