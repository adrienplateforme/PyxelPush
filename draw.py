import pyxel
import variable
from is_won import is_won
from draw_error import draw_error

def draw():

    # Problème avec les niveaux : on affiche l'écran d'erreur
    if variable.error != "":
        draw_error()
        return

    TILE_SIZE = variable.TILE_SIZE
    half = TILE_SIZE // 2      # milieu d'une case (12 si TILE_SIZE = 24)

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

        pyxel.circ(x + half, y + half, half // 2 - 1, 8)     # rayon 5 pour une case de 24

    # Dessiner les caisses
    for box in variable.boxes:

        x = box[0] * TILE_SIZE
        y = box[1] * TILE_SIZE

        if box in variable.targets:
            color = 10
        else:
            color = 9

        # 2 pixels de marge de chaque côté de la case
        pyxel.rect(x + 2, y + 2, TILE_SIZE - 4, TILE_SIZE - 4, color)

        pyxel.rectb(x + 2, y + 2, TILE_SIZE - 4, TILE_SIZE - 4, 4)

    # Dessiner le joueur
    x = variable.player[0] * TILE_SIZE
    y = variable.player[1] * TILE_SIZE

    pyxel.circ(x + half, y + half, half - 3, 14)     # rayon 9 pour une case de 24

    # Afficher les informations
    pyxel.text(5, variable.height * TILE_SIZE + 5, "Fleches : bouger   R : recommencer   Q : quitter", 7)
    pyxel.text(5, variable.height * TILE_SIZE + 15, "Coups : " + str(variable.moves), 7)

    record = variable.best_scores.get(variable.current_level, "-")
    pyxel.text(80, variable.height * TILE_SIZE + 15, "Record : " + str(record), 7)

    # Niveau actuel / nombre de niveaux, par exemple "Niveau : 1/3"
    pyxel.text(160, variable.height * TILE_SIZE + 15, "Niveau : " + str(variable.current_level) + "/" + str(variable.nb_levels), 7)

    # Afficher la victoire
    if is_won():
        pyxel.rect(20, 90, 200, 50, 0)

        # Dernier niveau gagné : tous les niveaux sont terminés
        if variable.current_level == variable.nb_levels:
            pyxel.text(56, 100, "Tous les niveaux sont termines !", 10)
            pyxel.text(98, 124, "Q : quitter", 7)
        # Autre niveau gagné
        else:
            pyxel.text(90, 100, "BRAVO ! GAGNE !", 10)
            pyxel.text(74, 124, "Entree : niveau suivant", 7)

        # Le score a battu le record
        if variable.new_record:
            pyxel.text(88, 112, "Nouveau record !", 11)