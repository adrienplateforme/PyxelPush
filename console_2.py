import pyxel

# Création de la carte
carte = [
    ["#", "#", "#", "#", "#", "#", "#"],
    ["#", "@", " ", " ", " ", " ", "#"],
    ["#", " ", " ", " ", " ", " ", "#"],
    ["#", " ", " ", "$", ".", " ", "#"],
    ["#", " ", " ", " ", " ", " ", "#"],
    ["#", "#", "#", "#", "#", "#", "#"]
]


# Afficher la carte
def afficher():

    for ligne in carte:
        for case in ligne:
            print(case, end=" ")
        print()


# Déplacer le joueur
def deplacer(dx, dy):

    # Trouver le joueur
    for y in range(len(carte)):
        for x in range(len(carte[y])):
            if carte[y][x] == "@" or carte[y][x] == "+":
                joueur_x = x
                joueur_y = y

    # Nouvelle position
    nx = joueur_x + dx
    ny = joueur_y + dy

    case = carte[ny][nx]

    # Vérifier le mur
    if case == "#":
        return

    # Si le joueur rencontre une caisse
    if case == "$" or case == "*":

        cx = nx + dx
        cy = ny + dy

        # Vérifier si la caisse peut avancer
        if carte[cy][cx] != " " and carte[cy][cx] != ".":
            return

        # Déplacer la caisse
        if carte[cy][cx] == ".":
            carte[cy][cx] = "*"
        else:
            carte[cy][cx] = "$"

        # Le joueur prend la place de la caisse
        if case == "*":
            carte[ny][nx] = "+"
        else:
            carte[ny][nx] = "@"

    else:

        # Déplacer le joueur
        if case == ".":
            carte[ny][nx] = "+"
        else:
            carte[ny][nx] = "@"

    # Effacer l'ancienne position du joueur
    if carte[joueur_y][joueur_x] == "+":
        carte[joueur_y][joueur_x] = "."
    else:
        carte[joueur_y][joueur_x] = " "


# Gestion du clavier
def update():

    if pyxel.btnp(pyxel.KEY_UP):
        deplacer(0, -1)
        afficher()

    if pyxel.btnp(pyxel.KEY_DOWN):
        deplacer(0, 1)
        afficher()

    if pyxel.btnp(pyxel.KEY_LEFT):
        deplacer(-1, 0)
        afficher()

    if pyxel.btnp(pyxel.KEY_RIGHT):
        deplacer(1, 0)
        afficher()

    if pyxel.btnp(pyxel.KEY_ESCAPE):
        pyxel.quit()


# Fonction d'affichage Pyxel
def draw():
    pass


# Démarrage de Pyxel
pyxel.init(160, 128, title="PyxelPush")

afficher()

pyxel.run(update, draw)
