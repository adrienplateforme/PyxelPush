import pyxel
import variable
from is_won import is_won

def draw():

    TILE_SIZE = variable.TILE_SIZE

    pyxel.cls(1)

    # Dessiner la carte
    for y in range(variable.height):
        for x in range(variable.width):

            px = x * TILE_SIZE
            py = y * TILE_SIZE

            # Dessiner le sol
            pyxel.rect(px, py, TILE_SIZE, TILE_SIZE, 11)

            # Dessiner les murs
            if variable.grid[y][x] == "#":
                pyxel.rect(px, py, TILE_SIZE, TILE_SIZE, 5)

            # Dessiner les cases
            pyxel.rectb(px, py, TILE_SIZE, TILE_SIZE, 3)

    # Dessiner les cibles
    for target in variable.targets:

        x = target[0] * TILE_SIZE
        y = target[1] * TILE_SIZE

        pyxel.circ(x + 12, y + 12, 5, 8)

    # Dessiner les caisses
    for box in variable.boxes:

        x = box[0] * TILE_SIZE
        y = box[1] * TILE_SIZE

        if box in variable.targets:
            color = 10
        else:
            color = 9

        pyxel.rect(x + 2, y + 2, 20, 20, color)

        pyxel.rectb(x + 2, y + 2, 20, 20, 4)

    # Dessiner le joueur
    x = variable.player[0] * TILE_SIZE
    y = variable.player[1] * TILE_SIZE

    pyxel.circ(x + 12, y + 12, 9, 14)

    # Afficher les informations
    pyxel.text(5, variable.height * TILE_SIZE + 5, "Fleches : bouger   R : recommencer   Q : quitter", 7)
    pyxel.text(5, variable.height * TILE_SIZE + 15, "Coups : " + str(variable.moves), 7)

    record = variable.best_scores.get(variable.current_level, "-")
    pyxel.text(80, variable.height * TILE_SIZE + 15, "Record : " + str(record), 7)

    # Afficher la victoire
    if is_won():
        # Dernier niveau gagné : tous les niveaux sont terminés
        if variable.current_level == variable.nb_levels:
            pyxel.rect(20, 95, 200, 40, 0)
            pyxel.text(56, 105, "Tous les niveaux sont termines !", 10)
            pyxel.text(98, 120, "Q : quitter", 7)
        # Autre niveau gagné
        else:
            pyxel.rect(20, 95, 200, 40, 0)
            pyxel.text(90, 105, "BRAVO ! GAGNE !", 10)
            pyxel.text(74, 120, "Entree : niveau suivant", 7)