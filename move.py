import variable
from is_won import is_won
from save_score import save_score

def move(dx, dy):

    new_x = variable.player[0] + dx
    new_y = variable.player[1] + dy

    # Vérifier que la position est dans la carte
    if new_x < 0 or new_x >= variable.width:
        return

    if new_y < 0 or new_y >= variable.height:
        return

    # Vérifier les murs
    if variable.grid[new_y][new_x] == "#":
        return

    new_position = [new_x, new_y]

    # Vérifier si une caisse est devant le joueur
    if new_position in variable.boxes:

        box_x = new_x + dx
        box_y = new_y + dy

        box_position = [box_x, box_y]

        # Vérifier les limites de la carte
        if box_x < 0 or box_x >= variable.width:
            return

        if box_y < 0 or box_y >= variable.height:
            return

        # Vérifier si la caisse rencontre un mur
        if variable.grid[box_y][box_x] == "#":
            return

        # Vérifier si une autre caisse bloque
        if box_position in variable.boxes:
            return

        # Déplacer la caisse
        index = variable.boxes.index(new_position)
        variable.boxes[index] = box_position

    # Déplacer le joueur
    variable.player = new_position
    variable.moves = variable.moves + 1

    # Niveau gagné : on enregistre le score
    if is_won():
        save_score()
