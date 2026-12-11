import variable

def load_level():

    # Les niveaux sont numérotés à partir de 1, la liste à partir de 0
    start_level = variable.levels[variable.current_level - 1]

    variable.grid = []
    variable.boxes = []
    variable.targets = []
    variable.player = None
    variable.moves = 0
    variable.new_record = False

    variable.height = len(start_level)
    variable.width = len(start_level[0])

    for y in range(variable.height):
        row = []

        for x in range(variable.width):
            symbol = start_level[y][x]

            if symbol == "#":
                row.append("#")
            else:
                row.append(" ")

            if symbol == "@":
                variable.player = [x, y]

            elif symbol == "$":
                variable.boxes.append([x, y])

            elif symbol == ".":
                variable.targets.append([x, y])

            elif symbol == "*":
                variable.boxes.append([x, y])
                variable.targets.append([x, y])

            elif symbol == "+":
                variable.player = [x, y]
                variable.targets.append([x, y])

        variable.grid.append(row)
