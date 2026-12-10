import pyxel
import copy

# ---------- DONNÉES ----------

niveaux = [
        [
        "########",
        "#      #",
        "# @$.  #",
        "#      #",
        "########",
    ],
    [
        "########",
        "#  .   #",
        "# @$$$ #",
        "#  . . #",
        "########",
    ],
    [
        "########",
        "#. $  .#",
        "#$@$#  #",
        "#. $  .#",
        "########",
    ],
]

TAILLE = 16        # pixels par case
HAUT = 16          # HUD haut
BAS = 16           # HUD bas
LARGEUR = 8 * TAILLE
HAUTEUR_MAX = 5 * TAILLE

niv = 0            # indice du niveau en cours
grille = []
depart = []
score = 0
total = 0
resets = 0
gagne = False


# ---------- LOGIQUE ----------

def charger(i):
    global grille, depart, score, gagne
    grille = [list(ligne) for ligne in niveaux[i]]
    depart = copy.deepcopy(grille)
    score = 0
    gagne = False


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

    if case1 == "#":                 # case1 est un mur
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


def reset():
    global grille, score, resets, gagne
    grille = copy.deepcopy(depart)
    score = 0
    resets += 1
    gagne = False


# ---------- GRAPHIQUE ----------

def texte_centre(y, s, col):
    x = (LARGEUR - len(s) * 4) // 2
    pyxel.text(x, y, s, col)


def update():
    global score, gagne, niv, total

    if pyxel.btnp(pyxel.KEY_R):
        reset()
        return

    if gagne:
        if pyxel.btnp(pyxel.KEY_RETURN) and niv < len(niveaux) - 1:
            total += score
            niv += 1
            charger(niv)
        return

    dx, dy = 0, 0
    if pyxel.btnp(pyxel.KEY_D) or pyxel.btnp(pyxel.KEY_RIGHT):
        dx = 1
    elif pyxel.btnp(pyxel.KEY_Q) or pyxel.btnp(pyxel.KEY_LEFT):
        dx = -1
    elif pyxel.btnp(pyxel.KEY_Z) or pyxel.btnp(pyxel.KEY_UP):
        dy = -1
    elif pyxel.btnp(pyxel.KEY_S) or pyxel.btnp(pyxel.KEY_DOWN):
        dy = 1

    if (dx or dy) and deplacer(grille, dx, dy):
        score += 1
        gagne = victoire(grille)


def dessiner_case(x, y, case):
    px, py = x * TAILLE, y * TAILLE + HAUT
    if case == "#":
        pyxel.rect(px, py, TAILLE, TAILLE, pyxel.COLOR_GRAY)
    elif case in "$*":
        pyxel.rect(px + 2, py + 2, TAILLE - 4, TAILLE - 4, pyxel.COLOR_ORANGE)
    elif case in "@+":
        pyxel.circ(px + 8, py + 8, 6, pyxel.COLOR_LIME)
    if case in ".+*":
        pyxel.rectb(px + 5, py + 5, 6, 6, pyxel.COLOR_RED)


def dessiner_hud():
    # haut : niveau, coups, resets
    pyxel.text(2, 2, f"Niveau {niv + 1}/{len(niveaux)} Score: {total + score}", pyxel.COLOR_WHITE)
    pyxel.text(2, 9, f"Coups: {score}  Resets: {resets}", pyxel.COLOR_WHITE)
    # bas : commandes
    y = HAUT + HAUTEUR_MAX + 2
    pyxel.text(2, y, "ZQSD/Fleches: deplacements", pyxel.COLOR_CYAN)
    pyxel.text(2, y + 7, "R: reset  Echap: quitter", pyxel.COLOR_CYAN)


def draw():
    pyxel.cls(pyxel.COLOR_BLACK)
    for y, ligne in enumerate(grille):
        for x, case in enumerate(ligne):
            dessiner_case(x, y, case)
    dessiner_hud()
    if gagne:
        cy = HAUT + HAUTEUR_MAX // 2 - 10   # milieu vertical de la zone de jeu
        # fond noir pour la lisibilité
        pyxel.rect(0, cy - 4, LARGEUR, 28, pyxel.COLOR_BLACK)
        if niv < len(niveaux) - 1:
            texte_centre(cy, "Victoire !", pyxel.COLOR_YELLOW)
            texte_centre(cy + 8, "Appuyez sur Entree", pyxel.COLOR_YELLOW)
            texte_centre(cy + 16, "pour continuer", pyxel.COLOR_YELLOW)
        else:
            texte_centre(cy, "Jeu termine !", pyxel.COLOR_YELLOW)
            texte_centre(cy + 8, f"Score final: {total + score}", pyxel.COLOR_YELLOW)


charger(niv)
pyxel.init(LARGEUR, HAUT + HAUTEUR_MAX + BAS, title="Pyxel Push")
pyxel.run(update, draw)