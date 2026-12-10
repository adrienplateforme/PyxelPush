import pyxel
import etat
from is_won import is_won

def draw():

    TILE_SIZE = etat.TILE_SIZE

    pyxel.cls(1)

    # Dessiner la carte
    for y in range(etat.height):
        for x in range(etat.width):

            px = x * TILE_SIZE
            py = y * TILE_SIZE

            # Dessiner le sol
            pyxel.rect(px, py, TILE_SIZE, TILE_SIZE, 11)

            # Dessiner les murs
            if etat.grid[y][x] == "#":
                pyxel.rect(px, py, TILE_SIZE, TILE_SIZE, 5)

            # Dessiner les cases
            pyxel.rectb(px, py, TILE_SIZE, TILE_SIZE, 3)

    # Dessiner les cibles
    for target in etat.targets:

        x = target[0] * TILE_SIZE
        y = target[1] * TILE_SIZE

        pyxel.circ(x + 12, y + 12, 5, 8)

    # Dessiner les caisses
    for box in etat.boxes:

        x = box[0] * TILE_SIZE
        y = box[1] * TILE_SIZE

        if box in etat.targets:
            color = 10
        else:
            color = 9

        pyxel.rect(x + 2, y + 2, 20, 20, color)

        pyxel.rectb(x + 2, y + 2, 20, 20, 4)

    # Dessiner le joueur
    x = etat.player[0] * TILE_SIZE
    y = etat.player[1] * TILE_SIZE

    pyxel.circ(x + 12, y + 12, 9, 14)

    # Afficher les informations
    pyxel.text(5, etat.height * TILE_SIZE + 5, "Fleches : bouger   R : recommencer   Q : quitter", 7)

    # Afficher la victoire
    if is_won():

        pyxel.rect(35, 55, 120, 35, 0)

        pyxel.text(65, 69, "BRAVO ! GAGNE !", 10)
