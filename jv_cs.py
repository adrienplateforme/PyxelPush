niveau = [
    "#######",
    "#     #",
    "# @$. #",
    "#     #",
    "#######",
]


grille = [list(ligne) for ligne in niveau]


def afficher(grille):
    for ligne in grille:
        print("".join(ligne))


def joueur_pos(grille):
    for y in range(len(grille)):
        for x in range(len(grille[y])):
            if grille[y][x] in "@+":
                return x, y


def victoire(grille):
    for ligne in grille:
        if "." in ligne or "+" in ligne:
            return False
    return True


def deplacer(grille, dx, dy):
    """Retourne True si le déplacement a réussi, False sinon."""
    x, y = joueur_pos(grille)

    x1, y1 = x + dx, y + dy          # case1 par rapport a la direction du joueur
    x2, y2 = x + 2*dx, y + 2*dy      # case2 par rapport a la direction du joueur

    case1 = grille[y1][x1]

    if case1 == "#":                # case1 est un mur
        return False

    if case1 in "$*":                # si case1 est une caisse
        case2 = grille[y2][x2]
        if case2 in "#$*":           # + si case2 est bloquante
            return False
        grille[y2][x2] = "*" if case2 == "." else "$"       # on avance la caisse et on vérifie sa case d'arrivée 
        grille[y1][x1] = "+" if case1 == "*" else "@"       # on avance le joueur et on vérifie sa case d'arrivée
    else:
        grille[y1][x1] = "+" if case1 == "." else "@"       # deplacement joueur sur case cible ou libre

    grille[y][x] = "." if grille[y][x] == "+" else " "      # on laisse propre derrière soi
    return True


score = 0
while True:
    afficher(grille)
    touche = input("z/q/s/d : ")
    directions = {"z": (0, -1), "s": (0, 1), "q": (-1, 0), "d": (1, 0)}
    if touche in directions:
        dx, dy = directions[touche]
        if deplacer(grille, dx, dy):
            score += 1
            if victoire(grille):
                afficher(grille)
                print("Victoire en", score, "coups !")
                break