import etat

def move(dx, dy):

    new_x = etat.player[0] + dx
    new_y = etat.player[1] + dy

    # Vérifier que la position est dans la carte
    if new_x < 0 or new_x >= etat.width:
        return

    if new_y < 0 or new_y >= etat.height:
        return

    # Vérifier les murs
    if etat.grid[new_y][new_x] == "#":
        return

    new_position = [new_x, new_y]

    # Vérifier si une caisse est devant le joueur
    if new_position in etat.boxes:

        box_x = new_x + dx
        box_y = new_y + dy

        box_position = [box_x, box_y]

        # Vérifier les limites de la carte
        if box_x < 0 or box_x >= etat.width:
            return

        if box_y < 0 or box_y >= etat.height:
            return

        # Vérifier si la caisse rencontre un mur
        if etat.grid[box_y][box_x] == "#":
            return

        # Vérifier si une autre caisse bloque
        if box_position in etat.boxes:
            return

        # Déplacer la caisse
        index = etat.boxes.index(new_position)
        etat.boxes[index] = box_position

    # Déplacer le joueur
    etat.player = new_position
