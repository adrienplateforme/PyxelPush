import os
import variable

def read_levels():
    # Lit le fichier des niveaux et renvoie la liste de tous les niveaux.
    # Chaque niveau est une liste de lignes, par exemple :
    # [ ["#####", "#@$.#", "#####"],  ← niveau 1
    #   ["#####", ...] ]              ← niveau 2

    levels = []

    if not os.path.exists(variable.LEVEL_FILE):
        return levels

    file = open(variable.LEVEL_FILE, "r")

    level = []      # le niveau en cours de lecture

    for line in file:
        line = line.rstrip("\n")

        # Ligne de commentaire : on l'ignore
        if line.startswith(";"):
            continue

        # Ligne vide : le niveau en cours est fini
        if line.strip() == "":
            if len(level) > 0:
                levels.append(level)
                level = []

        # Sinon : c'est une ligne de la carte
        else:
            level.append(line)

    # Le dernier niveau (s'il n'y a pas de ligne vide à la fin du fichier)
    if len(level) > 0:
        levels.append(level)

    file.close()

    return levels
