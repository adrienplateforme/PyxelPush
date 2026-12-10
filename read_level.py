def read_level(filename):

    file = open(filename, "r")

    level = []

    for line in file:
        line = line.rstrip("\n")
        level.append(line)

    file.close()

    return level
