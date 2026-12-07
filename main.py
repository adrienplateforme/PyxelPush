
# Jeu Sokoban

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
        print(" ".join(ligne))

# Début du jeu
while True:

    afficher()

    print("Z = Haut | S = Bas | Q = Gauche | D = Droite")
    print("E = Quitter")

    touche = input("Déplacement : ").lower()

    if touche == "e":
        break

    # Choisir la direction
    dx = 0
    dy = 0

    if touche == "z":
        dy = -1
    elif touche == "s":
        dy = 1
    elif touche == "q":
        dx = -1
    elif touche == "d":
        dx = 1
    else:
        print("Touche incorrecte")
        continue

    # Trouver le joueur
    for y in range(len(carte)):
        for x in range(len(carte[y])):
            if carte[y][x] == "@" or carte[y][x] == "+":
                joueur_x = x
                joueur_y = y

    # Calculer la prochaine case
    nx = joueur_x + dx
    ny = joueur_y + dy

    # Regarder ce qu'il y a devant le joueur
    case = carte[ny][nx]

    # Si c'est un mur
    if case == "#":
        print("Il y a un mur !")
        continue

    # Si c'est une caisse
    if case == "$" or case == "*":

        # Regarder la case derrière la caisse
        cx = nx + dx
        cy = ny + dy

        if carte[cy][cx] == " " or carte[cy][cx] == ".":

            # Déplacer la caisse
            if carte[cy][cx] == ".":
                carte[cy][cx] = "*"
            else:
                carte[cy][cx] = "$"

            # Déplacer le joueur à la place de la caisse
            if case == "*":
                carte[ny][nx] = "+"
            else:
                carte[ny][nx] = "@"

        else:
            print("Impossible de pousser la caisse !")
            continue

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

    print()

print("Fin du jeu !")
