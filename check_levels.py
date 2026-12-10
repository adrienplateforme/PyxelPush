import os
import variable

def check_levels():
    # Vérifie que les niveaux sont corrects avant de lancer le jeu.
    # S'il y a un problème, on écrit un message dans variable.error
    # (le texte est sans accent car la police de Pyxel n'en a pas).
    # Si tout va bien, variable.error reste vide : "".

    # 1. Le fichier des niveaux existe-t-il ?
    if not os.path.exists(variable.LEVEL_FILE):
        variable.error = "Fichier introuvable :\n" + variable.LEVEL_FILE
        return

    # 2. Le fichier contient-il au moins un niveau ?
    if variable.nb_levels == 0:
        variable.error = "Aucun niveau dans le fichier :\n" + variable.LEVEL_FILE
        return

    # 3. On vérifie chaque niveau, un par un
    first_level = variable.levels[0]

    for i in range(variable.nb_levels):
        level = variable.levels[i]
        name = "Niveau " + str(i + 1) + " : "

        nb_players = 0
        nb_boxes = 0
        nb_targets = 0

        for line in level:

            # Toutes les lignes doivent avoir la même longueur
            if len(line) != len(level[0]):
                variable.error = name + "toutes les lignes doivent\navoir la meme longueur"
                return

            for symbol in line:

                if symbol not in "#@$.*+ ":
                    variable.error = name + "symbole inconnu '" + symbol + "'"
                    return

                if symbol == "@" or symbol == "+":
                    nb_players = nb_players + 1
                if symbol == "$" or symbol == "*":
                    nb_boxes = nb_boxes + 1
                if symbol == "." or symbol == "*" or symbol == "+":
                    nb_targets = nb_targets + 1

        if nb_players != 1:
            variable.error = name + "il faut un seul joueur\n(@ ou +), il y en a " + str(nb_players)
            return

        if nb_boxes == 0:
            variable.error = name + "il faut au moins une caisse"
            return

        if nb_boxes != nb_targets:
            variable.error = name + str(nb_boxes) + " caisse(s) pour\n" + str(nb_targets) + " cible(s), il en faut autant"
            return

        # La fenêtre a la taille du niveau 1 : les autres doivent être pareils
        if len(level) != len(first_level) or len(level[0]) != len(first_level[0]):
            variable.error = name + "doit avoir la meme taille\nque le niveau 1"
            return
