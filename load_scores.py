import os
import variable

def load_scores():
    # Lit les meilleurs scores enregistrés dans le fichier
    variable.best_scores = {}

    # Première partie : le fichier n'existe pas encore
    if not os.path.exists(variable.SCORE_FILE):
        return

    file = open(variable.SCORE_FILE, "r")

    for line in file:
        parts = line.strip().split(";")      # "2;42" devient ["2", "42"]
        if len(parts) == 2:
            variable.best_scores[int(parts[0])] = int(parts[1])

    file.close()
