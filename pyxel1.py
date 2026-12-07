import pyxel

# -------------------------
# 1. PARAMETRES DU JEU
# -------------------------

TILE_SIZE = 24

# -------------------------
# 2. CHARGEMENT DU NIVEAU
# -------------------------

def read_level(filename):

    file = open(filename, "r")

    level = []

    for line in file:
        line = line.rstrip("\n")
        level.append(line)

    file.close()

    return level

def load_level():
    global grid, player, boxes, targets
    global width, height

    start_level = read_level("niveau1.txt")

    grid = []
    boxes = []
    targets = []
    player = None

    height = len(start_level)
    width = len(start_level[0])

    for y in range(height):
        row = []

        for x in range(width):
            symbol = start_level[y][x]

            if symbol == "#":
                row.append("#")
            else:
                row.append(" ")

            if symbol == "@":
                player = [x, y]

            elif symbol == "$":
                boxes.append([x, y])

            elif symbol == ".":
                targets.append([x, y])

            elif symbol == "*":
                boxes.append([x, y])
                targets.append([x, y])

            elif symbol == "+":
                player = [x, y]
                targets.append([x, y])

        grid.append(row)

# -------------------------
# 3. DEPLACEMENT DU JOUEUR
# -------------------------

def move(dx, dy):
    global player

    new_x = player[0] + dx
    new_y = player[1] + dy

    # Vérifier que la position est dans la carte
    if new_x < 0 or new_x >= width:
        return

    if new_y < 0 or new_y >= height:
        return

    # Vérifier les murs
    if grid[new_y][new_x] == "#":
        return

    new_position = [new_x, new_y]

    # Vérifier si une caisse est devant le joueur
    if new_position in boxes:

        box_x = new_x + dx
        box_y = new_y + dy

        box_position = [box_x, box_y]

        # Vérifier les limites de la carte
        if box_x < 0 or box_x >= width:
            return

        if box_y < 0 or box_y >= height:
            return

        # Vérifier si la caisse rencontre un mur
        if grid[box_y][box_x] == "#":
            return

        # Vérifier si une autre caisse bloque
        if box_position in boxes:
            return

        # Déplacer la caisse
        index = boxes.index(new_position)
        boxes[index] = box_position

    # Déplacer le joueur
    player = new_position

# -------------------------
# 4. VERIFIER LA VICTOIRE
# -------------------------

def is_won():
    for target in targets:
        if target not in boxes:
            return False
    return True

# -------------------------
# 5. RECOMMENCER LE NIVEAU
# -------------------------

def restart():
    load_level()

# -------------------------
# 6. GESTION DU CLAVIER
# -------------------------

def update():
    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()

    if pyxel.btnp(pyxel.KEY_UP):
        move(0, -1)

    if pyxel.btnp(pyxel.KEY_DOWN):
        move(0, 1)

    if pyxel.btnp(pyxel.KEY_LEFT):
        move(-1, 0)

    if pyxel.btnp(pyxel.KEY_RIGHT):
        move(1, 0)

    if pyxel.btnp(pyxel.KEY_R):
        restart()

    if pyxel.btnp(pyxel.KEY_ESCAPE):
        pyxel.quit()

# -------------------------
# 7. AFFICHAGE DU JEU
# -------------------------

def draw():

    pyxel.cls(1)

    # Dessiner la carte
    for y in range(height):
        for x in range(width):

            px = x * TILE_SIZE
            py = y * TILE_SIZE

            # Dessiner le sol
            pyxel.rect(px, py, TILE_SIZE, TILE_SIZE, 11)

            # Dessiner les murs
            if grid[y][x] == "#":
                pyxel.rect(px, py, TILE_SIZE, TILE_SIZE, 5)

            # Dessiner les cases
            pyxel.rectb(px, py, TILE_SIZE, TILE_SIZE, 3)

    # Dessiner les cibles
    for target in targets:

        x = target[0] * TILE_SIZE
        y = target[1] * TILE_SIZE

        pyxel.circ(x + 12, y + 12, 5, 8)

    # Dessiner les caisses
    for box in boxes:

        x = box[0] * TILE_SIZE
        y = box[1] * TILE_SIZE

        if box in targets:
            color = 10
        else:
            color = 9

        pyxel.rect(x + 2, y + 2, 20, 20, color)

        pyxel.rectb(x + 2, y + 2, 20, 20, 4)

    # Dessiner le joueur
    x = player[0] * TILE_SIZE
    y = player[1] * TILE_SIZE

    pyxel.circ(x + 12, y + 12, 9, 14)

    # Afficher les informations
    pyxel.text(5, height * TILE_SIZE + 5, "Fleches : bouger   R : recommencer   Q : quitter", 7)

    # Afficher la victoire
    if is_won():

        pyxel.rect(35, 55, 120, 35, 0)

        pyxel.text(65, 69, "BRAVO ! GAGNE !", 10)

# -------------------------
# 8. LANCEMENT DU JEU
# -------------------------

if __name__ == "__main__":
    load_level()
    pyxel.init(
    width * TILE_SIZE,
    height * TILE_SIZE + 25,
    title="Pyxel Push"
)
    pyxel.run(update, draw)